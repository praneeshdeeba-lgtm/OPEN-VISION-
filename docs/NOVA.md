NOVA – Local AI Assistant

1. Introduction

NOVA is the AI assistant integrated into OPEN VISION.

It uses a locally hosted language model to generate responses to user messages.

2. Technology

NOVA currently uses:

- Python backend
- llama.cpp
- GGUF language models
- HTTP API communication
- Browser-based chat interface

3. How NOVA Works

1. A user opens the OPEN VISION website.
2. The user authenticates.
3. A message is submitted through the chat interface.
4. The Python backend forwards the request to llama.cpp.
5. The local language model generates a response.
6. The backend returns the response to the browser.

4. Model Server

Expected model API:

"http://127.0.0.1:8081/v1/chat/completions"

The model server must be running for NOVA to generate responses.

5. Local AI Advantages

- Local inference.
- Control over model selection.
- Reduced dependence on external AI APIs.
- Opportunities for low-cost experimentation.
- Flexible hardware configurations.

6. Current Limitations

- Response quality depends on the selected model.
- Performance depends on available hardware resources.
- Community-wide learning is not implemented.
- Distributed intelligence is a future development goal.

7. Future Development

Possible improvements include better model integration, conversation management, multiple model support, and community-contributed knowledge.

---

NOVA is an experimental component of OPEN VISION.
