You are building Exercise 1: Lab Equipment Dashboard.

Create a simple static HTML and CSS website using the following workspace structure:

workspace1/
├── data/
│   └── lab_equipment.md
├── requirements.md
├── index.html
├── style.css
└── README.md

First, read the existing `requirements.md` file and use it to decide which data fields should be shown on the page.

The raw data is stored in `data/lab_equipment.md`. It contains 8 lab instruments and the following columns:

- id
- name
- room
- current_status
- last_used
- next_inspection
- owner
- maintainer
- parts
- config_specs
- notes
- maintainer_personal_email

The final dashboard should not simply copy every column from the raw data. It should only show the fields selected in `requirements.md`.

Build `index.html` as a static HTML page with:

- A meaningful page title
- A short introduction paragraph
- A dashboard table
- One row for each of the 8 pieces of equipment
- Clear column headings
- Status labels for:
  - available
  - in_use
  - needs_attention

Use the following fields in the table unless the requirements file says otherwise:

- name
- room
- current_status
- last_used
- next_inspection
- owner
- maintainer
- notes

Do not display:

- id
- parts
- config_specs
- maintainer_personal_email

Create `style.css` to make the page readable and visually clear.

The design should:

- Use plain CSS
- Use a white background
- Use dark red as the main accent color, inspired by Empa colors
- Make the table readable with spacing and borders
- Highlight equipment that needs attention clearly
- Use different styles or colors for available, in-use, and needs-attention statuses
- Be usable without JavaScript
- Work by opening `index.html` directly in a browser

Create a `README.md` that explains:

- What the project is
- Which files are included
- How to open the dashboard
- That no server is required

Important:

- Keep the solution simple.
- Use semantic HTML where possible.
- Do not use external libraries.
- Do not include personal maintainer email addresses on the page.
- Make sure all 8 instruments from the data file appear in the table.