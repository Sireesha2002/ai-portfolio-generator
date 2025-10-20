# Interactive Portfolio Generator Demo
# This shows how the prompt system works

def demo_interactive_prompts():
    print("🎨 Interactive Portfolio Generator Demo")
    print("=" * 50)
    
    # Simulate user responses
    user_responses = {
        "name": "Sarah Johnson",
        "title": "UX Designer & Frontend Developer", 
        "bio": "I create beautiful, user-centered digital experiences that make technology accessible to everyone.",
        "skills": "Figma, React, TypeScript, CSS, User Research, Prototyping",
        "projects": "E-commerce redesign, Mobile app for healthcare, Accessibility audit tool",
        "template": "modern",
        "accent": "#FF6B6B",
        "extra_instructions": "Make it colorful and playful, focus on user experience projects"
    }
    
    print("📝 User Input Prompts:")
    print(f"1. Name: {user_responses['name']}")
    print(f"2. Title: {user_responses['title']}")
    print(f"3. Bio: {user_responses['bio']}")
    print(f"4. Skills: {user_responses['skills']}")
    print(f"5. Projects: {user_responses['projects']}")
    print(f"6. Template: {user_responses['template']}")
    print(f"7. Accent Color: {user_responses['accent']}")
    print(f"8. Extra Instructions: {user_responses['extra_instructions']}")
    
    print("\n🤖 AI Prompt Generated:")
    print("=" * 50)
    
    # This is what gets sent to the AI
    ai_prompt = f"""Build a static personal portfolio.

User brief:
- Name: {user_responses['name']}
- Title: {user_responses['title']}
- Bio: {user_responses['bio']}
- Skills: {user_responses['skills']}
- Projects (raw text or 'none'): {user_responses['projects']}

Branding & layout directives:
- Template style: {user_responses['template']} → Large hero, bold accent, rounded cards, soft shadows, ample white space, sans-serif vibe.
- Primary accent color: {user_responses['accent']}
- Layout: sticky header with anchor links; centered hero; readable sections; cards for projects; clean contact section.
- SEO: basic meta tags and social preview fallback.

Behavior:
- If projects are not detailed, generate 3 plausible placeholders with believable descriptions and tags.
- Create index.html, styles.css, and script.js.
- Use --accent CSS variable value: {user_responses['accent']}.

Additional request:
{user_responses['extra_instructions']}"""
    
    print(ai_prompt)
    
    print("\n✨ Result: AI generates custom HTML, CSS, and JS files")
    print("   based on these personalized inputs!")

if __name__ == "__main__":
    demo_interactive_prompts()


