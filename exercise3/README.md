# Exercise 3 — Live Lab Equipment Dashboard

## Overview

Students build a full-stack laboratory dashboard that connects to a live REST API.

Unlike previous exercises, students do not create a mock backend. Instead, they consume an existing laboratory equipment API and build their own application around it.

The solution consists of:

- FastAPI backend
- HTML/CSS/JavaScript frontend
- SQLite persistence layer
- Live connection to a remote API

The dashboard allows users to:

- Browse laboratory equipment
- View equipment details
- Reserve equipment
- Start measurement runs
- Track run progress
- View measurement results
- Store activity history in SQLite

## Learning Goals

- REST API consumption
- FastAPI development
- Dynamic frontend development
- State management
- Polling long-running jobs
- SQLite persistence
- Automated testing

## Architecture

Browser → FastAPI → Live Equipment API

Base URL:
https://ai-coding.app.empa.ch/lab-equipment
