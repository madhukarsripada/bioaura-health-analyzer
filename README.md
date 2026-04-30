# BioAura Systems

**BioAura Systems** is an AI-powered health risk insight platform tailored specifically for tech executives. 

### The Problem It Solves
High-performing tech executives often accumulate extensive structured health data (blood work, wearables, genetic markers) but lack the time and specialized medical knowledge to interpret what it means for their long-term performance. BioAura solves this by instantly translating complex lab results and biometric data into actionable, plain-language risk summaries and optimization plans.

### How It Works
1. **Data Input:** Users upload structured health data (e.g., CSVs of blood panels or JSON from wearable APIs).
2. **LLM Prompt Construction:** The backend orchestrates a dynamic prompt, combining the user's raw biometric markers with established clinical reference ranges and a specialized persona instruction set.
3. **Response Parsing:** The LLM generates insights which are strictly parsed as a predefined JSON schema, ensuring consistent data structures.
4. **Report Generation & Delivery:** The parsed data is mapped into a clean, executive-friendly dashboard and delivered securely via email/PDF.

### Product Decisions
* **Prompt Structure:** I opted for a highly constrained, few-shot prompting approach. Instead of letting the LLM generate free-text medical advice, the prompt forces it to output categorized risk vectors (Low/Medium/High) and specific lifestyle levers. This reduces hallucination and makes the output actionable.
* **Pricing Model:** I implemented a freemium model. The free tier provides basic risk stratification on top-level markers (e.g., lipid panels), while the paid tier unlocks deep correlations across multiple data sources (e.g., sleep data + cortisol levels) and personalized longevity protocols. 
* **The Free/Paid Boundary:** I learned that giving away too much in the free tier caused high API cost burn without conversion. By restricting the free tier to *identifying* the problem and gating the *solution/action plan* behind the paid tier, conversion rates improved significantly.

### Tech Stack
* **Frontend:** HTML5, CSS3, Vanilla JS (for maximum control over the bespoke, premium UI aesthetic).
* **Backend Integration / Serverless:** Node.js on Vercel for lightweight API routes and email delivery.
* **LLM Engine:** Python & OpenAI API for robust prompt orchestration, data validation, and Pydantic schema enforcement.
* **Email Delivery:** Resend API for reliable transactional email delivery of executive summaries.

*(Note: Portions of this repository represent a proof of concept / prototype, particularly the mock LLM pipeline which demonstrates the architectural flow rather than serving as a production medical device.)*

### What I'd Do Differently (Retrospective)
If I were to rebuild this from scratch today:
1. **Directly leverage the OpenAI Structured Outputs API:** Instead of manually parsing and retrying JSON responses, I would use the native Structured Outputs feature to guarantee schema compliance out of the box, reducing latency and error handling overhead.
2. **Implement Async Task Queues:** For heavy biometric profiles, the LLM generation can take 10-15 seconds. I would move this off serverless functions (which can timeout) and onto a robust background queue (like Celery or BullMQ) with WebSocket or polling updates to the client.
3. **Bring in a Vector Database:** For long-term users, storing their historical health reports in a lightweight vector DB (like Pinecone) would allow the LLM to perform longitudinal analysis, answering questions like "How has my metabolic risk changed over the last 3 quarters?"
