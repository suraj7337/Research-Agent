# Agentic AI Researcher

An end-to-end Research Agent built with FastAPI that demonstrates core Agentic AI concepts including planning, multi-step reasoning, web research, verification, report generation, and real-time progress streaming.

## Features

* Task Planning Agent

  * Breaks complex user queries into smaller research tasks.

* Web Research Agent

  * Performs web searches using DDGS.
  * Collects and summarizes information for each task.

* Verification Agent

  * Reviews research outputs.
  * Identifies missing information and potential issues.
  * Produces improved summaries.

* Report Generation Agent

  * Synthesizes verified findings into a structured Markdown report.

* Real-Time Streaming

  * Streams agent execution progress using Server-Sent Events (SSE).

* Multi-Provider LLM Support

  * Supports multiple AI providers through a common interface.
  * Easily extensible for Gemini, OpenAI, Azure OpenAI, and other models.

* Async Architecture

  * Uses Python async/await for concurrent task execution.

* Report Persistence

  * Automatically saves generated reports as Markdown files.

* SQLite Storage

  * Stores report metadata and history.

## Agent Workflow

User Query
↓
Planner Agent
↓
Research Tasks
↓
Web Research Agent
↓
Verification Agent
↓
Report Generation Agent
↓
Markdown Report

## Tech Stack

* FastAPI
* Python
* SQLite
* Server-Sent Events (SSE)
* DDGS Search
* Gemini / OpenAI Compatible LLM Interface
* AsyncIO

## Learning Objectives

This project demonstrates key Agentic AI patterns:

* Tool Calling
* Planning
* Multi-Step Reasoning
* Agent Orchestration
* Reflection / Verification
* Report Synthesis
* Streaming Agent Progress
