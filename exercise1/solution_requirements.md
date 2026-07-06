# Requirements — Lab Equipment Dashboard

## User

Lab team members who need to quickly check shared equipment.

## Purpose

Show which equipment is available, in use, or needs attention.

## Must Show

- Equipment name
- Room
- Current status
- Last used
- Next inspection
- Owner
- Maintainer
- Notes

## Must Not Show

- `id`
- `parts`
- `config_specs`
- `maintainer_personal_email`

These fields are either too technical, not useful for the dashboard, or private.

## Display

Use a table with one row per instrument.

Highlight the status clearly:

- `available`
- `in_use`
- `needs_attention`

## Design

Use simple HTML and CSS.

The page should be readable, use a light background, and include dark red as an accent color.