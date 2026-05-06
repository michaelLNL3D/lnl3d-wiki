"""
MkDocs Macros - Dozuki/iFixit-style guide templates.

Usage in any .md file:

  {{ guide_header("Title", "Printer models", "15 min", "moderate") }}
  {{ guide_requirements(
      tools=["7mm wrench", "Heat-resistant gloves"],
      parts=["MK8 nozzle - $2.00"]
  ) }}
  {{ step(1, "Heat the Nozzle", ["photo1.png", "photo2.png"],
      bullets=[
          "Set nozzle to **240°C**",
          "Wait for temperature to stabilize",
      ],
      warning="The nozzle will be extremely hot!",
  ) }}
  {{ step(2, "Remove Old Nozzle", ["remove1.png"],
      bullets=[
          ("red", "Do NOT force if stuck"),
          ("green", "Unscrew counter-clockwise"),
      ],
      info="T0 = left nozzle, T1 = right nozzle",
  ) }}
  {{ guide_footer([
      ("Related Guide", "path/to/guide.md"),
      ("First Print", "../getting-started/first-print.md"),
  ]) }}

Bullet colors: pass a tuple ("red", "text") for colored markers.
Plain strings get default black bullets.
Available colors: red, orange, yellow, green, blue, light-blue, violet, black

Callout types: warning=, info=, danger= (one per step, or use callouts= for multiple)
"""

def define_env(env):
    """Define macros for Dozuki-style guide templates."""

    @env.macro
    def guide_header(title, models="", time="", difficulty=""):
        """Render the guide header with title, model compatibility, time, and difficulty."""
        meta_parts = []
        if models:
            meta_parts.append(f'<span><strong>Written for:</strong> {models}</span>')
        if time:
            meta_parts.append(f'<span><strong>Time:</strong> {time}</span>')
        if difficulty:
            diff_class = difficulty.lower()
            meta_parts.append(f'<span class="difficulty {diff_class}">{difficulty.title()}</span>')

        meta_html = "\n  ".join(meta_parts)

        return f"""<div class="guide-header">
<h1>{title}</h1>
<div class="guide-meta">
  {meta_html}
</div>
</div>"""

    @env.macro
    def guide_requirements(tools=None, parts=None):
        """Render the tools and parts requirement box."""
        html = '<div class="guide-requirements">\n'

        if tools:
            html += '<div>\n<h3>Tools Required</h3>\n<ul>\n'
            for tool in tools:
                html += f'  <li>{tool}</li>\n'
            html += '</ul>\n</div>\n'

        if parts:
            html += '<div>\n<h3>Parts Needed</h3>\n<ul>\n'
            for part in parts:
                html += f'  <li>{part}</li>\n'
            html += '</ul>\n</div>\n'

        html += '</div>'
        return html

    def _render_bullet(bullet):
        """Render a single bullet point, with optional color marker."""
        if isinstance(bullet, tuple) and len(bullet) == 2:
            color, text = bullet
            return f'<li><span class="marker {color}"></span>{text}</li>'
        else:
            return f'<li>{bullet}</li>'

    def _render_callout(callout_type, text):
        """Render a step callout (warning/info/danger)."""
        icons = {
            'warning': '⚠️',
            'info': 'ℹ️',
            'danger': '🛑',
        }
        icon = icons.get(callout_type, 'ℹ️')
        return f"""<div class="step-callout {callout_type}">
  <span class="step-callout-icon">{icon}</span>
  <span>{text}</span>
</div>"""

    @env.macro
    def step(number, title, images=None, bullets=None,
             warning="", info="", danger="", callouts=None):
        """
        Render a complete guide step.

        Args:
            number: Step number (int)
            title: Step title (str)
            images: List of image paths relative to the page (list of str)
            bullets: List of instruction bullets. Each can be:
                     - A string (default black bullet)
                     - A tuple of (color, text) for colored markers
            warning: Warning callout text (str, optional)
            info: Info callout text (str, optional)
            danger: Danger callout text (str, optional)
            callouts: List of (type, text) tuples for multiple callouts (optional)
        """
        images = images or []
        bullets = bullets or []
        step_id = f"step{number}"

        # Resolve image paths: paths not starting with http or /
        # are treated as relative to docs/ root and prefixed with the
        # site base path. Reads site_url from config so project sites
        # (e.g. /lnl3d-wiki/) work correctly alongside root domain sites.
        def resolve_img(path):
            if path.startswith(('http://', 'https://', '/')):
                return path
            from urllib.parse import urlparse
            site_url = env.conf.get('site_url', '/')
            base_path = urlparse(site_url).path.rstrip('/')
            return base_path + '/' + path

        # --- Image column ---
        img_html = '<div class="step-images">\n'
        if images:
            main_src = resolve_img(images[0])
            img_html += f'  <img class="main-image" id="{step_id}-main" src="{main_src}" alt="Step {number}: {title}" onclick="openLightbox(this)">\n'

            if len(images) > 1:
                img_html += '  <div class="step-thumbnails">\n'
                for i, img in enumerate(images):
                    src = resolve_img(img)
                    active = ' class="active"' if i == 0 else ''
                    img_html += f'    <img src="{src}"{active} onclick="swapImage(\'{step_id}-main\', this)" alt="Step {number} image {i+1}">\n'
                img_html += '  </div>\n'
        img_html += '</div>'

        # --- Text column ---
        text_html = f"""<div class="step-text">
<h3><span class="step-number">{number}</span> {title}</h3>
<ul>
"""
        for bullet in bullets:
            text_html += f"  {_render_bullet(bullet)}\n"
        text_html += "</ul>\n"

        # Callouts
        if warning:
            text_html += _render_callout('warning', warning) + "\n"
        if info:
            text_html += _render_callout('info', info) + "\n"
        if danger:
            text_html += _render_callout('danger', danger) + "\n"
        if callouts:
            for ctype, ctext in callouts:
                text_html += _render_callout(ctype, ctext) + "\n"

        text_html += "</div>"

        return f"""<div class="guide-step">
{img_html}
{text_html}
</div>"""

    @env.macro
    def guide_footer(links=None, message="Reassembly Complete"):
        """
        Render the guide conclusion with related links.

        Args:
            links: List of (title, url) tuples
            message: Conclusion heading text
        """
        html = f"""<div class="guide-conclusion">
<h2>{message}</h2>
"""
        if links:
            link_parts = [f'<a href="{url}">{title}</a>' for title, url in links]
            html += '<p><strong>Related Guides:</strong> '
            html += ' · '.join(link_parts)
            html += '</p>\n'

        html += """<p><em>Need help? Contact us at <a href="mailto:support@lnl3d.com">support@lnl3d.com</a> or call +1 760-566-7858</em></p>
</div>

<!-- Lightbox overlay -->
<div class="lightbox-overlay" id="lightbox" onclick="closeLightbox()">
  <img id="lightbox-img" src="data:image/gif;base64,R0lGODlhAQABAAD/ACwAAAAAAQABAAACADs=" alt="Enlarged view">
</div>

<script>
function swapImage(mainId, thumb) {
  var main = document.getElementById(mainId);
  main.src = thumb.src;
  main.alt = thumb.alt || '';
  var siblings = thumb.parentElement.querySelectorAll('img');
  siblings.forEach(function(t) { t.classList.remove('active'); });
  thumb.classList.add('active');
}
function openLightbox(img) {
  var lb = document.getElementById('lightbox');
  document.getElementById('lightbox-img').src = img.src;
  lb.classList.add('active');
  document.body.style.overflow = 'hidden';
}
function closeLightbox() {
  document.getElementById('lightbox').classList.remove('active');
  document.body.style.overflow = '';
}
document.addEventListener('keydown', function(e) {
  if (e.key === 'Escape') closeLightbox();
});
</script>"""
        return html
