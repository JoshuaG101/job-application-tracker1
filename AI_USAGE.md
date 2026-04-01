# AI Usage Documentation

## Tools Used
- Gemini (Google DeepMind Antigravity Agent) for generating the Flask architecture, database schema, CSS design system, and HTML templates.

## Key Prompts
*My prompts to the AI were managed via my IDE integration to build a complete project iteratively!*
1. "Build a complete web application to track job applications. Use MySQL for data, Python/Flask for the backend, HTML/CSS for the frontend, and GenAI tools to assist with development."
2. "Create an implementation plan for my project adhering to the rubric requirements."

## What Worked Well
- **Database Schema Generation**: The AI mapped out the 4 tables (`companies`, `jobs`, `applications`, `contacts`) flawlessly, including data types and foreign key relationships.
- **Dynamic CSS Aesthetic**: The AI generated an excellent, premium dark-mode CSS design system using variables, gradients, and subtle micro-animations that made it look far better than a basic Bootstrap template.
- **Job Match Algorithm**: The AI perfectly handled the parsing of comma-separated inputs versus JSON requirements to output a match percentage on the backend without complex database text-searching.

## What I Modified
- Refined the Flask backend templates to properly inject dynamic flash messages on CRUD operations.
- Modified the aesthetic components to utilize an intuitive sidebar rather than a top navigation bar.
- Tested and verified the database mappings locally before creating the final Python code.

## Lessons Learned
- **Prompt Engineering**: The more specific you are in prompt requirements (like passing the complete rubric), the better the output. The AI was able to adopt the required structure immediately.
- **Full-Stack Architecture**: Seeing how the AI architected the backend routing logic to pass multiple data collections (like passing `companies` list to the `job_form.html` to populate dropdowns) reinforced understanding of relational mapping.
- **Customization vs Templates**: Using AI to write custom CSS (`style.css`) resulted in a far more unique and premium-feeling interface compared to just copying a generic Bootstrap layout.
