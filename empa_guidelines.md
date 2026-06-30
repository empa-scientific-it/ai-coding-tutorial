# Engineering Standards & Guidelines: The Three Pillars of Software

**Purpose:** This document outlines the fundamental engineering principles for all repositories within our organization. It bridges the gap between high-level project goals and technical execution, ensuring consistency, reliability, and maintainability across our distributed systems and technical stacks.

---

## Pillar 1: Understanding & Direction
*(Constantly validating that you are building the right thing)*

### 1. Define your audience
* **High-Level:** Know exactly who the stakeholders and the end-users are. Even if this is just you.
* **Technical Execution:** Map out distinct user personas, system actors, and downstream consumers. Define their needs. Communicate often, get feedback.

### 2. Requirements Engineering
* **High-Level:** Translate an idea into concrete needs and a problem you are solving.
* **Technical Execution:** Write down what is required from your application. Try to understand why it is wanted, so the underlying problem you are solving. Avoid the "I want this" only later to discover that is not what was actually required. Dig deep enough to understand which tradeoffs to make such as consistency vs. availability, robustness vs flexibility. This ties into side constraints like compute or governance so you don't have to rebuild halfway through.

### 3. Be clear and measurable
* **High-Level:** Write requirements that leave little to no room for guessing.
* **Technical Execution:** Translate requirements into concrete objectives. Instead of "fast response," or "can handle large data" specify "p95 latency of < 200ms under a load of 100 req/sec." or "renders a plot of up to 1 Mil. Datapoints and filesize of up to 10 GB".


---

## Pillar 2: Crafting & Architecture
*(Writing code that solves the problem without creating new ones)*

### 1. Keep it simple
* **High-Level:** Avoid overcomplicating things, be aware the complexity has a cost.
* **Technical Execution:**  Prefer straightforward, intuitive architectures over high performing complex optimization unless the domain demands it. Complexity slows you down. Avoid premature optimization—do not add caching layers or async until monitoring or performance proves they are necessary.

### 2. Structure well & stay modular
* **High-Level:** Build in small, self-contained blocks that are easy to replace and maintain.
* **Technical Execution:** Design cohesive boundaries using Domain-Driven Design principles. Whether building microservices or modular monoliths, ensure high cohesion and low coupling. Try to keep a minimal core block and add features on top. Design stateless services wherever possible to simplify horizontal scaling and make testing simpler.

### 3. Follow standards
* **High-Level:** Stick to common coding practices so others have an easier time reading your work.
* **Technical Execution:** Many languages and frameworks have their uninforced but very useful and reasonable standards. You may rely on linters (e.g., Black, Ruff, ESLint) or AI tools to help with consitency. 

### 4. Test as you go
* **High-Level:** Write tests to prove your code works during development, not just at the end.
* **Technical Execution:** Maintain a healthy testing pyramid: fast unit tests, fewer integration tests, and minimal heavy end-to-end tests. Tests should run automatically, on every commit if possible. Code that cannot be tested is code that is architecturally flawed (usually due to tight coupling or hidden state).

---

## Pillar 3: Health & Maintenance
*(Ensuring the project survives handoffs, time, and scaling)*

### 1. Document thoroughly and Refactor often
* **High-Level:** Explain *why* you made certain technical choices, not just what the code does. Tidy up your repository, remove dead code, and organize your files frequently.
* **Technical Execution:** The code explains *how*; documentation explains *why*. Maintain an updated `README.md` with strict onboarding steps, local setup, and infrastructure prerequisites.

### 2. Set strict finish lines
* **High-Level:** Don't let projects stay open-ended. Define what a working version looks like and finish it.
* **Technical Execution:** Establish a rigorous Definition of Done (DoD). A feature is not "done" when the code is written; it is done when it is merged, tested, documented, deployed to a staging/production environment, and observable via logging and metrics. Prevent always trying to add the next small feature by rigidly pushing new ideas to the backlog for the next release cycle.

### 3. Know your limits
* **High-Level:** Be honest about your current level of understanding before implementing something new or modifying something existing.
* **Technical Execution:** It is completely fine if you are not a familiar with a framework or a programming language. However, if you are touching a complex system for the first time, pause and establish a baseline understanding first. Avoid blindly copy-pasting configurations or AI-generated code. Take the time to research the minimum fundamentals, or reach out to an expert for a quick introduction. Building with tools you don't fully understand inevitably creates unmaintainable "black box" systems.

### 4. Short iteration cycles
* **High-Level:** Set up a process where releasing the next iteration is fast, repeatable, and hands-off.
* **Technical Execution:** Strive for quick feedback. Develop locally what you can. Try to fully automate CI/CD pipelines. Implement GitOps practices so that your infrastructure and deployments are declarative, version-controlled, and automatically synchronized.