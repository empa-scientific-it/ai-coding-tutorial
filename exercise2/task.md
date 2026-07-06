## Learning Objectives

By completing this exercise, you will practice:

- Reading and understanding an unfamiliar codebase
- Debugging Python applications
- Interpreting error messages and stack traces
- Writing meaningful automated tests
- Extending existing functionality
- Working with a real-world web application framework (Streamlit)
- Learning how to navigate framework documentation and apply best practices

> **Hint:** When working on this exercise, you may consult the Streamlit documentation and other official documentation sources to better understand framework behavior, components, and recommended implementation patterns.

---

## Existing Application

The codebase contains several issues that prevent the application from working as intended.

Your goal is to:

- Investigate the current behavior
- Identify and fix the problems you encounter
- Verify your fixes with automated tests
- Ensure the existing functionality works correctly

---

## Additional Feature Development

After fixing the application, implement **one or more** of the following enhancements:

### Option 1 — Equipment Search

Add a search feature that allows users to quickly find equipment by name.

Requirements:

- Search input in the UI
- Case-insensitive matching
- Results update based on the entered search term

### Option 2 — Equipment Management

Allow users to update equipment information directly from the application.

Requirements:

- Select an equipment item from the interface
- Modify either:
  - the equipment status, or
  - the equipment owner/maintainer
- Persist the change in the application's data
- Display a success message after a successful update

Examples:

- Change equipment from `available` to `in_use`
- Assign a different owner or maintainer to an instrument
- Mark equipment as `needs_attention`

### Option 3 — Room Filter

Allow users to filter equipment by laboratory room.

Requirements:

- Room selection control in the sidebar
- Ability to view equipment from one or multiple rooms
- Room filter works together with the existing filters

---

## Deliverables

### Fixed Application

The application should:

- Start successfully
- Load and display equipment data correctly
- Perform all existing functionality without errors

### Tests

Use pytest to create automated tests covering:

- Data loading
- Equipment filtering
- Equipment management logic
- Any newly added feature

### Documentation

Complete `requirements.md` and document:

- The issues you found
- How you fixed them
- The tests you added
- The additional functionality you implemented
- Any assumptions or design decisions

Do not forget the `README.md` in the workspace to describe how to run the application.

---
