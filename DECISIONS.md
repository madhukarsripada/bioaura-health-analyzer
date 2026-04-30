# Engineering Decision Log

This document captures key technical and product decisions made during the development of BioAura Systems.

---

### Decision 1: Choosing Python for the LLM Engine over Node.js
* **Why:** While the frontend and API routes are in JavaScript, the LLM orchestration logic required heavy data validation and parsing. Python's ecosystem (specifically Pydantic and robust LLM libraries) made it much easier to enforce strict schemas on the medical data and prompt outputs.
* **Trade-off accepted:** Maintaining a polyglot repository (Node for API/Frontend delivery, Python for backend logic) increases deployment complexity, but the developer velocity gained in prompt engineering outweighed the operational overhead.

### Decision 2: Stateless Serverless Architecture
* **Why:** To minimize hosting costs and simplify deployment during the prototyping phase, I designed the system to be stateless. Health data is processed in-memory during the request lifecycle rather than stored persistently.
* **Trade-off accepted:** This prevents out-of-the-box historical tracking for users unless they re-upload their data. However, it completely bypassed complex HIPAA/data-privacy compliance hurdles required for storing sensitive medical records persistently.

### Decision 3: Enforcing Strict JSON Output from the LLM
* **Why:** The dashboard UI required specific fields (Risk Level, Biomarker, Actionable Insight) to render correctly. Free-form text generation would break the UI layout.
* **Trade-off accepted:** Forcing the LLM into strict JSON sometimes results in malformed syntax or truncated responses if the token limit is reached, necessitating a retry mechanism and increasing latency.

### Decision 4: Freemium Model with Gated Action Plans
* **Why:** Providing a fully comprehensive report for free resulted in unsustainable OpenAI API costs.
* **Trade-off accepted:** Restricting the free tier to merely *identifying* risks (without providing the mitigation protocols) might frustrate some users, but it creates a clear value proposition for the paid tier while keeping free-tier API costs manageable.

### Decision 5: Using Vanilla CSS and JS for the Frontend
* **Why:** I wanted a highly bespoke, premium "executive" aesthetic with specific micro-animations that felt completely custom. 
* **Trade-off accepted:** Development time was slightly longer compared to using a component library like Tailwind or Material UI, and managing state across complex DOM interactions required careful orchestration.
