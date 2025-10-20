# prompts.py

TEMPLATES = {
    "modern": "Large hero, bold accent, rounded cards, soft shadows, ample white space, sans-serif vibe.",
    "serif": "Editorial feel, generous line-height, elegant serif headings, subtle dividers, print-like spacing.",
    "dark": "Dark background, high contrast text, neon-accent buttons, very clear focus rings and a11y.",
    "grid": "Card-heavy layout, grid/masonry projects, tag filters, compact badges, minimal borders.",
}

SYSTEM_PROMPT = """You are a senior web developer.
Return ONLY a compact JSON manifest that describes a complete, static, mobile-first portfolio website.

The JSON must have this exact schema:
{
  "site_name": "string",
  "files": [
    {"path": "index.html", "content": "..." },
    {"path": "styles.css", "content": "..." },
    {"path": "script.js", "content": "..." }
  ]
}

Rules:
- Fully static (no build tools). Pure HTML, CSS, and minimal JS.
- Semantic HTML5, accessible landmarks (header, nav, main, footer), ARIA where helpful.
- Sections: Hero, About, Skills (chips), Projects (cards with tags), Contact (mailto + inline SVG social icons).
- Mobile-first responsive design (flex/grid), keyboard nav, visible focus styles.
- CSS: define :root { --accent: <hex>; } and use it for buttons, links, highlights.
- Provide subtle transitions and respect prefers-reduced-motion.
- No external fonts/CDNs; everything must work offline.
- JS: only for mobile menu toggle and smooth in-page navigation (guard with prefers-reduced-motion).
- Clean, readable, production-ready code.
- No explanations, no markdown; output a single valid JSON object only.
"""

def make_user_prompt(
    name: str,
    title: str,
    bio: str,
    skills_csv: str,
    projects_text: str,
    template_key: str,
    accent_hex: str,
    user_freeform_prompt: str = "",
) -> str:
    template_desc = TEMPLATES.get(template_key, TEMPLATES["modern"])
    return f"""Build a static personal portfolio.

User brief:
- Name: {name.strip()}
- Title: {title.strip()}
- Bio: {bio.strip()}
- Skills: {skills_csv.strip()}
- Projects (raw text or 'none'): {projects_text.strip()}

Branding & layout directives:
- Template style: {template_key} → {template_desc}
- Primary accent color: {accent_hex}
- Layout: sticky header with anchor links; centered hero; readable sections; cards for projects; clean contact section.
- SEO: basic meta tags and social preview fallback.

Behavior:
- If projects are not detailed, generate 3 plausible placeholders with believable descriptions and tags.
- Create index.html, styles.css, and script.js.
- Use --accent CSS variable value: {accent_hex}.

Additional request:
{user_freeform_prompt.strip()}
"""
