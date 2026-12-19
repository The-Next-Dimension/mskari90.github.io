# Connect the AI engine

The GitHub Pages site is a static frontend. The OpenAI API key must never be placed in this repository or in browser JavaScript. The FastAPI backend calls the OpenAI Responses API using a server-side secret.

## Deploy the backend on Render

1. Open https://render.com and sign in.
2. Choose **New + → Blueprint**.
3. Connect the GitHub repository `The-Next-Dimension/mskari90.github.io`.
4. Select the branch containing this change after it is merged into `main`.
5. Render reads `render.yaml` and creates the Python web service.
6. In the service's **Environment** settings, add `OPENAI_API_KEY` with your API key as its secret value. Do not commit the key to GitHub or paste it into the website.
7. Deploy. Wait for the service to become Live.
8. Test `https://YOUR-SERVICE.onrender.com/health` and `https://YOUR-SERVICE.onrender.com/api/v1/creative/status`.
9. Open the GitHub Pages website, paste the Render service URL into **Backend API address**, and select **Check connection**.

## Configuration

- `OPENAI_API_KEY`: required, server-side secret.
- `OPENAI_MODEL`: defaults to `gpt-6.3-astra`; change it to a model enabled for your API project if necessary.
- `AI_REQUESTS_PER_HOUR`: in-memory per-IP guard, defaults to 20. This is a basic guard, not a substitute for production authentication or provider spending limits.

OpenAI API usage is billed separately from a ChatGPT subscription. Set a budget/usage alert in the API platform before testing.

## What this enables

The first integration supports song concepts, original lyrics, hooks, draft rewrites, and flow/cadence notes. It does not generate audio. Instrumental and vocal generation are a separate provider integration planned for the next stage.
