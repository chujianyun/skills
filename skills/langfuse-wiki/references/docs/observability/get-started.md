# Get Started with Tracing

This guide walks you through ingesting your first trace into Langfuse. If you're looking to understand what tracing is and why it matters, check out the [Observability Overview](overview.md) first. For details on how traces are structured in Langfuse and how it works in the background, see [Core Concepts](concepts.md).

Langfuse is open source. Use [Langfuse Cloud](https://langfuse.com/cloud) (hosted by Langfuse, free tier, no infrastructure to run) or [self-host](https://langfuse.com/self-hosting) it. The instrumentation code is the same for both.

h2]:mt-6 [&>h2]:mb-4">

<a id="agentic-installation"></a>
## Agentic installation

Install the [Langfuse Agent Skill](https://github.com/langfuse/skills) to let your coding agent access all Langfuse features. If your agent supports MCP, also add the [Langfuse Docs MCP server](../langfuse-docs-mcp-server.md) (`https://langfuse.com/api/mcp`, no authentication) so it can look up current documentation while it works.

**Ask your coding agent**

Ask your coding agent to install the skill by pointing to the [GitHub repository](https://github.com/langfuse/skills) and instruct it to get started with tracing.

```txt filename="Agent instruction"
Install the Langfuse Agent Skill from github.com/langfuse/skills
and use it to add tracing to this application with Langfuse
following best practices.
```

**Langfuse MCP**

_**Requires** an MCP client that supports [MCP skills](https://modelcontextprotocol.io/extensions/skills/overview) (such as Claude Code 2.1.331 or later) and a Langfuse API key._

Connect the [Langfuse MCP server](../api-and-data-platform/features/mcp-server.md#bundled-skills) to load the bundled skill automatically:

```bash
export LANGFUSE_SECRET_KEY="sk-lf-..."
# EU region
export LANGFUSE_HOST="https://cloud.langfuse.com"
# US region: https://us.cloud.langfuse.com
# Japan region: https://jp.cloud.langfuse.com
# HIPAA region: https://hipaa.cloud.langfuse.com
# Self-hosted: your deployment URL

claude mcp add --transport http langfuse "$LANGFUSE_HOST/api/public/mcp" \
  --header "Authorization: Bearer $LANGFUSE_SECRET_KEY"
```

For other MCP clients, see [MCP server setup](../api-and-data-platform/features/mcp-server.md#set-up).

Then prompt your agent:

```txt filename="Agent instruction"
Add tracing to this application with Langfuse following best practices.
```

**Cursor plugin**

Langfuse has a [Cursor Plugin](https://cursor.com/docs/plugins) that includes the skill automatically.

  [Install Plugin in Cursor](https://cursor.com/marketplace/langfuse)

Then prompt your agent:

```txt filename="Agent instruction"
Add tracing to this application with Langfuse following best practices.
```

**Manual installation**

Install via npm ([skills CLI](https://www.npmjs.com/package/skills)):

```bash
npx skills add langfuse/skills --skill "langfuse"
```

If you want to target a specific agent directly:

```bash
npx skills add langfuse/skills --skill "langfuse" --agent "<agent-id>"
```

**Alternatively you can manually clone the skill**

1. Clone repo somewhere stable

```bash
git clone https://github.com/langfuse/skills.git /path/to/langfuse-skills
```

2. Make sure your agent's skills dir exists

```bash
mkdir -p /path/to/<agent-skill-root>/skills
```

3. Symlink the skill folder

```bash
ln -s /path/to/langfuse-skills/skills/langfuse /path/to/<agent-skill-root>/skills/langfuse
```

Then prompt your agent:

```txt filename="Agent instruction"
Add tracing to this application with Langfuse following best practices.
```

<a id="manual-installation"></a>
## Manual installation

This guide helps you get started with Langfuse tracing manually.

### Get API keys

1.  [Create Langfuse account](https://cloud.langfuse.com/auth/sign-up) or [self-host Langfuse](https://langfuse.com/self-hosting).
2.  Create new API credentials in the project settings.

### Ingest your first trace

The Python SDK needs Python 3.11 or later, and the JS/TS SDK needs Node.js 22 or later. On an older version, the package manager installs an older SDK major without a message.

Choose your framework, SDK, or OpenTelemetry setup to get started. If your
application already emits OTEL spans, start with the OpenTelemetry guide.
(Langfuse calls spans [observations](concepts.md#observations-traces-and-sessions); `span` is also a specific observation type.)

**OpenAI SDK (Python)**

Langfuse's OpenAI SDK is a drop-in replacement for the OpenAI client that automatically records your model calls without changing how you write code. If you already use the OpenAI python SDK, you can start using Langfuse with minimal changes to your code.

Start by installing the Langfuse SDK and the OpenAI SDK. The Langfuse wrapper uses the OpenAI client that you install, and it sends traces in the background.

```bash
pip install langfuse openai
```

Set your Langfuse credentials as environment variables so the SDK knows which project to write to.

```bash filename=".env"
LANGFUSE_SECRET_KEY="sk-lf-..."
LANGFUSE_PUBLIC_KEY="<your-project-id>"
LANGFUSE_BASE_URL="https://cloud.langfuse.com" # 🇪🇺 EU region
# Other Langfuse data regions include 🇺🇸 US: https://us.cloud.langfuse.com, 🇯🇵 Japan: https://jp.cloud.langfuse.com and ⚕️ HIPAA: https://hipaa.cloud.langfuse.com
```

The SDK reads environment variables, not the file itself, so load the file into your shell first with `set -a; . ./.env; set +a`.

Swap the regular OpenAI import to Langfuse’s OpenAI drop-in. It behaves like the regular OpenAI client while also recording each call for you.

```python
from langfuse.openai import openai
```

Use the OpenAI SDK as you normally would. The wrapper captures the prompt, model and output and forwards everything to Langfuse.

```python
completion = openai.chat.completions.create(
  name="test-chat",
  model="gpt-4o",
  messages=[
      {"role": "system", "content": "You are a very accurate calculator. You output only the result of the calculation."},
      {"role": "user", "content": "1 + 1 = "}],
  metadata={"someMetadataKey": "someValue"},
)
```

- [Full OpenAI SDK documentation](https://langfuse.com/integrations/model-providers/openai-py)
- [Notebook example](https://colab.research.google.com/github/langfuse/langfuse-docs/blob/main/cookbook/integration_openai_sdk.ipynb)

**OpenAI SDK (JS/TS)**

Langfuse's JS/TS OpenAI SDK wraps the official client so your model calls are automatically traced and sent to Langfuse. If you already use the OpenAI JavaScript SDK, you can start using Langfuse with minimal changes to your code.

First install the Langfuse OpenAI wrapper. It extends the official client to send traces in the background.

**Install packages**

Install the Langfuse OpenAI wrapper, the official OpenAI SDK, and the Langfuse OpenTelemetry integration required for tracing.

```sh
npm install @langfuse/openai openai @langfuse/otel
```

**Add credentials**

Add your Langfuse credentials to your environment variables so the SDK knows which project to write to.

```bash filename=".env"
LANGFUSE_SECRET_KEY = "sk-lf-..."
LANGFUSE_PUBLIC_KEY = "<your-project-id>"
LANGFUSE_BASE_URL = "https://cloud.langfuse.com" # 🇪🇺 EU region
# Other Langfuse data regions include 🇺🇸 US: https://us.cloud.langfuse.com, 🇯🇵 Japan: https://jp.cloud.langfuse.com and ⚕️ HIPAA: https://hipaa.cloud.langfuse.com
```

**Initialize OpenTelemetry**

Install the OpenTelemetry SDK, which the Langfuse integration uses under the hood to capture the data from each OpenAI call.

```bash
npm install "@opentelemetry/sdk-node@>=0.202.0 <0.300.0"
```

Next is initializing the Node SDK. You can do that either in a dedicated instrumentation file or directly at the top of your main file.

**Inline setup**

The inline setup is the simplest way to get started. It works well for projects where your main file is executed first and import order is straightforward.

We can now initialize the `LangfuseSpanProcessor` and start the SDK. The `LangfuseSpanProcessor` is the part that takes that collected data and sends it to your Langfuse project.

Important: start the SDK before initializing the logic that needs to be traced to avoid losing data.

```ts
import { NodeSDK } from "@opentelemetry/sdk-node";
import { LangfuseSpanProcessor } from "@langfuse/otel";

const sdk = new NodeSDK({
  spanProcessors: [new LangfuseSpanProcessor()],
});

sdk.start();
```

**Instrumentation file**

The instrumentation file often preferred when you're using frameworks that have complex startup order (Next.js, serverless, bundlers) or if you want a clean, predictable place where tracing is always initialized first.

Create an `instrumentation.ts` file, which sets up the _collector_ that gathers data about each OpenAI call. The `LangfuseSpanProcessor` is the part that takes that collected data and sends it to your Langfuse project.

```ts filename="instrumentation.ts" /LangfuseSpanProcessor/
import { NodeSDK } from "@opentelemetry/sdk-node";
import { LangfuseSpanProcessor } from "@langfuse/otel";

const sdk = new NodeSDK({
  spanProcessors: [new LangfuseSpanProcessor()],
});

sdk.start();
```

Import the `instrumentation.ts` file first so all later imports run with tracing enabled.

```ts filename="index.ts"
import "./instrumentation"; // Must be the first import
```

Wrap your normal OpenAI client. From now on, each OpenAI request is automatically collected and forwarded to Langfuse.

**Wrap OpenAI client**

```ts
import OpenAI from "openai";
import { observeOpenAI } from "@langfuse/openai";

const openai = observeOpenAI(new OpenAI());

const res = await openai.chat.completions.create({
    messages: [{ role: "system", content: "Tell me a story about a dog." }],
    model: "gpt-4o",
    max_tokens: 300,
});
```

- [Full OpenAI SDK documentation](https://langfuse.com/integrations/model-providers/openai-js)

**Vercel AI SDK**

Langfuse's Vercel AI SDK integration uses OpenTelemetry to automatically trace your AI calls. If you already use the Vercel AI SDK, you can start using Langfuse with minimal changes to your code.

**Install packages**

Install AI SDK 7, OpenTelemetry, and the Langfuse integration packages.

```bash
npm install ai @ai-sdk/openai @langfuse/vercel-ai-sdk @langfuse/tracing @langfuse/otel "@opentelemetry/sdk-node@>=0.202.0 <0.300.0"
```

**Add credentials**

Set your Langfuse credentials as environment variables so the SDK knows which project to write to.

```bash filename=".env"
LANGFUSE_SECRET_KEY = "sk-lf-..."
LANGFUSE_PUBLIC_KEY = "<your-project-id>"
LANGFUSE_BASE_URL = "https://cloud.langfuse.com" # 🇪🇺 EU region
# Other Langfuse data regions include 🇺🇸 US: https://us.cloud.langfuse.com, 🇯🇵 Japan: https://jp.cloud.langfuse.com and ⚕️ HIPAA: https://hipaa.cloud.langfuse.com
```

**Initialize OpenTelemetry with Langfuse**

Set up the OpenTelemetry SDK with the Langfuse span processor and register the Langfuse Vercel AI SDK telemetry integration once at application startup.

```typescript
import { registerTelemetry } from "ai";
import { NodeSDK } from "@opentelemetry/sdk-node";
import { LangfuseSpanProcessor } from "@langfuse/otel";
import { LangfuseVercelAiSdkIntegration } from "@langfuse/vercel-ai-sdk";

const sdk = new NodeSDK({
  spanProcessors: [new LangfuseSpanProcessor()],
});

sdk.start();

registerTelemetry(new LangfuseVercelAiSdkIntegration());
```

**Run AI SDK calls**

After telemetry is registered, AI SDK 7 emits telemetry by default. Use `telemetry` to set a function name, include selected runtime context keys, or opt out of telemetry for a specific call.

```typescript
import { generateText } from "ai";
import { openai } from "@ai-sdk/openai";

const { text } = await generateText({
  model: openai("gpt-5.1"),
  prompt: "What is the weather like today?",
  telemetry: {
    functionId: "weather-chat",
  },
});
```

- [Full Vercel AI SDK documentation](https://langfuse.com/integrations/frameworks/vercel-ai-sdk)

**LangChain (Python)**

Langfuse's LangChain integration uses a callback handler to record and send traces to Langfuse. If you already use LangChain, you can start using Langfuse with minimal changes to your code.

First install the Langfuse SDK and your LangChain SDK.

```bash
pip install langfuse langchain-openai
```

Add your Langfuse credentials as environment variables so the callback handler knows which project to write to.

```bash filename=".env"
LANGFUSE_SECRET_KEY="sk-lf-..."
LANGFUSE_PUBLIC_KEY="<your-project-id>"
LANGFUSE_BASE_URL="https://cloud.langfuse.com" # 🇪🇺 EU region
# Other Langfuse data regions include 🇺🇸 US: https://us.cloud.langfuse.com, 🇯🇵 Japan: https://jp.cloud.langfuse.com and ⚕️ HIPAA: https://hipaa.cloud.langfuse.com
```

Initialize the Langfuse callback handler. LangChain has its own callback system, and Langfuse listens to those callbacks to record what your chains and LLMs are doing.

```python
from langfuse.langchain import CallbackHandler

langfuse_handler = CallbackHandler()
```

Add the Langfuse callback handler to your chain. The Langfuse callback handler plugs into LangChain’s event system. Every time the chain runs or the LLM is called, LangChain emits events, and the handler turns those into traces and observations in Langfuse.

```python {10}
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOpenAI(model_name="gpt-4o")
prompt = ChatPromptTemplate.from_template("Tell me a joke about {topic}")
chain = prompt | llm

response = chain.invoke(
    {"topic": "cats"},
    config={"callbacks": [langfuse_handler]})
```

- [Full LangChain SDK documentation](https://langfuse.com/integrations/frameworks/langchain)
- [Notebook](https://colab.research.google.com/github/langfuse/langfuse-docs/blob/main/cookbook/integration_langchain.ipynb)

**LangChain (JS/TS)**

Langfuse's LangChain integration uses a callback handler to record and send traces to Langfuse. If you already use LangChain, you can start using Langfuse with minimal changes to your code.

First install the Langfuse core SDK and the LangChain integration.

```bash
npm install @langfuse/langchain @langfuse/otel langchain @langchain/core @langchain/openai zod
```

Add your Langfuse credentials as environment variables so the integration knows which project to send your traces to.

```bash filename=".env"
LANGFUSE_SECRET_KEY = "sk-lf-..."
LANGFUSE_PUBLIC_KEY = "<your-project-id>"
LANGFUSE_BASE_URL = "https://cloud.langfuse.com" # 🇪🇺 EU region
# Other Langfuse data regions include 🇺🇸 US: https://us.cloud.langfuse.com, 🇯🇵 Japan: https://jp.cloud.langfuse.com and ⚕️ HIPAA: https://hipaa.cloud.langfuse.com
```

**Initialize OpenTelemetry**

Install the OpenTelemetry SDK, which the Langfuse integration uses under the hood to capture the data from each OpenAI call.

```bash
npm install "@opentelemetry/sdk-node@>=0.202.0 <0.300.0"
```

Next is initializing the Node SDK. You can do that either in a dedicated instrumentation file or directly at the top of your main file.

**Inline setup**

The inline setup is the simplest way to get started. It works well for projects where your main file is executed first and import order is straightforward.

We can now initialize the `LangfuseSpanProcessor` and start the SDK. The `LangfuseSpanProcessor` is the part that takes that collected data and sends it to your Langfuse project.

Important: start the SDK before initializing the logic that needs to be traced to avoid losing data.

```ts
import { NodeSDK } from "@opentelemetry/sdk-node";
import { LangfuseSpanProcessor } from "@langfuse/otel";

const sdk = new NodeSDK({
  spanProcessors: [new LangfuseSpanProcessor()],
});

sdk.start();
```

**Instrumentation file**

The instrumentation file often preferred when you're using frameworks that have complex startup order (Next.js, serverless, bundlers) or if you want a clean, predictable place where tracing is always initialized first.

Create an `instrumentation.ts` file, which sets up the _collector_ that gathers data about each OpenAI call. The `LangfuseSpanProcessor` is the part that takes that collected data and sends it to your Langfuse project.

```ts filename="instrumentation.ts" /LangfuseSpanProcessor/
import { NodeSDK } from "@opentelemetry/sdk-node";
import { LangfuseSpanProcessor } from "@langfuse/otel";

const sdk = new NodeSDK({
  spanProcessors: [new LangfuseSpanProcessor()],
});

sdk.start();
```

Import the `instrumentation.ts` file first so all later imports run with tracing enabled.

```ts filename="index.ts"
import "./instrumentation"; // Must be the first import
```

Finally, initialize the Langfuse `CallbackHandler` and add it to your chain. The `CallbackHandler` listens to the LangChain agent's actions and prepares that information to be sent to Langfuse.

```typescript
import { CallbackHandler } from "@langfuse/langchain";

// Initialize the Langfuse CallbackHandler
const langfuseHandler = new CallbackHandler();
```

The line `{ callbacks: [langfuseHandler] }` is what attaches the `CallbackHandler` to the agent.

```typescript /{ callbacks: [langfuseHandler] }/
import { createAgent, tool } from "langchain";
import * as z from "zod";

const getWeather = tool(
  (input) => `It's always sunny in ${input.city}!`,
  {
    name: "get_weather",
    description: "Get the weather for a given city",
    schema: z.object({
      city: z.string().describe("The city to get the weather for"),
    }),
  }
);

const agent = createAgent({
  model: "openai:gpt-5-mini",
  tools: [getWeather],
});

console.log(
    await agent.invoke(
        { messages: [{ role: "user", content: "What's the weather in San Francisco?" }] },
        { callbacks: [langfuseHandler] }
    )
);
```

- [Full Langchain SDK documentation](https://langfuse.com/integrations/frameworks/langchain)

**Python SDK**

The Langfuse Python SDK gives you full control over how you instrument your application and can be used with any other framework.

**1. Install package:**

```bash
pip install langfuse
```

**2. Add credentials:**

```bash filename=".env"
LANGFUSE_SECRET_KEY="sk-lf-..."
LANGFUSE_PUBLIC_KEY="<your-project-id>"
LANGFUSE_BASE_URL="https://cloud.langfuse.com" # 🇪🇺 EU region
# Other Langfuse data regions include 🇺🇸 US: https://us.cloud.langfuse.com, 🇯🇵 Japan: https://jp.cloud.langfuse.com and ⚕️ HIPAA: https://hipaa.cloud.langfuse.com
```

The SDK reads environment variables, not the file itself, so load the file into your shell first with `set -a; . ./.env; set +a`.

**3. Instrument your application:**

Instrumentation means adding code that records what’s happening in your application so it can be sent to Langfuse. There are three main ways of instrumenting your code with the Python SDK.

In this example we will use the [context manager](sdks/instrumentation.md#context-manager). You can also use the [decorator](sdks/instrumentation.md#observe-wrapper) or create [manual observations](sdks/instrumentation.md#manual-observations).

```python
from langfuse import get_client

langfuse = get_client()

# Raises an error that names invalid credentials if the keys or the host are wrong
langfuse.auth_check()

# Create a span using a context manager
with langfuse.start_as_current_observation(as_type="span", name="process-request") as span:
    # Your processing logic here
    span.update(output="Processing complete")

    # Create a nested generation for an LLM call
    with langfuse.start_as_current_observation(as_type="generation", name="llm-response", model="gpt-3.5-turbo") as generation:
        # Your LLM call logic here
        generation.update(output="Generated response")

# All spans are automatically closed when exiting their context blocks


# Flush events in short-lived applications
langfuse.flush()
```

_[When should I call `langfuse.flush()`?](concepts.md#background-processing)_

**4. Run your application and see the trace in Langfuse:**

![First trace in Langfuse](../../assets/images/docs/observability/first-trace-python.png)

See the [trace in Langfuse](https://cloud.langfuse.com/project/cloramnkj0002jz088vzn1ja4/traces/b8789d62464dc7627016d9748a48ad0d?observation=5c7c133ec919ded7&timestamp=2025-12-03T14:56:19.285Z).

- [Full Python SDK documentation](sdks/overview.md)

**JS/TS SDK**

Use the Langfuse JS/TS SDK to wrap any LLM or Agent

**Install packages**

Install the Langfuse tracing SDK, the Langfuse OpenTelemetry integration, and the OpenTelemetry Node SDK.

```sh
npm install @langfuse/tracing @langfuse/otel "@opentelemetry/sdk-node@>=0.202.0 <0.300.0"
```

**Add credentials**

Add your Langfuse credentials to your environment variables so the tracing SDK knows which Langfuse project it should send your recorded data to.

```bash filename=".env"
LANGFUSE_SECRET_KEY = "sk-lf-..."
LANGFUSE_PUBLIC_KEY = "<your-project-id>"
LANGFUSE_BASE_URL = "https://cloud.langfuse.com" # 🇪🇺 EU region
# Other Langfuse data regions include 🇺🇸 US: https://us.cloud.langfuse.com, 🇯🇵 Japan: https://jp.cloud.langfuse.com and ⚕️ HIPAA: https://hipaa.cloud.langfuse.com
```

**Initialize OpenTelemetry**

Create an `instrumentation.ts` to register the Langfuse span processor so traces reach Langfuse.

```ts filename="instrumentation.ts" /LangfuseSpanProcessor/
import { NodeSDK } from "@opentelemetry/sdk-node";
import { LangfuseSpanProcessor } from "@langfuse/otel";

export const sdk = new NodeSDK({
  spanProcessors: [new LangfuseSpanProcessor()],
});

sdk.start();
```

**Instrument application**

Instrumentation means adding code that records what’s happening in your application so it can be sent to Langfuse. Here, OpenTelemetry acts as the system that collects those recordings.

```ts filename="index.ts"
import { sdk } from "./instrumentation"; // Must be the first import
import { startActiveObservation, startObservation } from "@langfuse/tracing";

async function main() {
  // startActiveObservation creates a trace for this block of work.
  // Everything inside automatically becomes part of that trace.
  await startActiveObservation("user-request", async (span) => {
    span.update({
      input: { query: "What is the capital of France?" },
    });

    // This generation will automatically be a child of "user-request" because of the startObservation function.
    const generation = startObservation(
      "llm-call",
      {
        model: "gpt-4",
        input: [{ role: "user", content: "What is the capital of France?" }],
      },
      { asType: "generation" },
    );

    // ... your real LLM call would happen here ...

    generation
      .update({
        output: { content: "The capital of France is Paris." }, // update the output of the generation
      })
      .end(); // mark this nested observation as complete

    // Add final information about the overall request
    span.update({ output: "Successfully answered." });
  });
}

// Shutdown flushes events and is required for short-lived applications
main().finally(() => sdk.shutdown());
```

_[When do I need to use `shutdown()`?](concepts.md#background-processing)_

**Run application**

```bash
npx tsx --env-file=.env index.ts
```

- [Full JS/TS SDK documentation](sdks/overview.md)
- [Notebook](https://langfuse.com/guides/cookbook/js_langfuse_sdk)

**OpenTelemetry (API)**

- [OpenTelemetry (OTEL) guide](https://langfuse.com/integrations/native/opentelemetry)

Send OTLP spans straight to the Langfuse API from an OTEL SDK, a collector,
or plain `curl`:

```bash
export LANGFUSE_PUBLIC_KEY="<your-project-id>"
export LANGFUSE_SECRET_KEY="sk-lf-..."
export LANGFUSE_HOST="https://cloud.langfuse.com" # EU region

TRACE_ID=$(openssl rand -hex 16)
SPAN_ID=$(openssl rand -hex 8)
START=$(($(date +%s) * 1000000000))

curl -X POST "$LANGFUSE_HOST/api/public/otel/v1/traces" \
  -H "Authorization: Bearer $LANGFUSE_SECRET_KEY" \
  -H "langfuse-project-id: $LANGFUSE_PUBLIC_KEY" \
  -H "Content-Type: application/json" \
  -H "x-langfuse-ingestion-version: 4" \
  --data-binary @- <<JSON
{"resourceSpans": [{"scopeSpans": [{"spans": [{
  "traceId": "$TRACE_ID",
  "spanId": "$SPAN_ID",
  "name": "hello-langfuse",
  "startTimeUnixNano": "$START",
  "endTimeUnixNano": "$((START + 1000000))",
  "attributes": [
    {
      "key": "langfuse.observation.input",
      "value": {"stringValue": "Hello, Langfuse!"}
    },
    {
      "key": "langfuse.observation.output",
      "value": {"stringValue": "Hello from curl!"}
    }
  ]
}]}]}]}
JSON
```

Point `LANGFUSE_HOST` at your [data region](https://langfuse.com/security/data-regions) or
self-hosted deployment. See the [OpenTelemetry property
mapping](https://langfuse.com/integrations/native/opentelemetry#property-mapping) to add model,
usage, user, session, and other Langfuse attributes.

- [OTLP endpoint reference](https://api.reference.langfuse.com/#tag/opentelemetry/POST/api/public/otel/v1/traces)

**More integrations**

Explore all integrations and frameworks that Langfuse supports.

- [OpenTelemetry (OTEL)](https://langfuse.com/integrations/native/opentelemetry)
- [Vercel AI SDK](https://langfuse.com/integrations/frameworks/vercel-ai-sdk)
- [Llamaindex](https://langfuse.com/integrations/frameworks/llamaindex)
- [CrewAI](https://langfuse.com/integrations/frameworks/crewai)
- [Ollama](https://langfuse.com/integrations/model-providers/ollama)
- [LiteLLM](https://langfuse.com/integrations/gateways/litellm)
- [AutoGen](https://langfuse.com/integrations/frameworks/autogen)
- [Google ADK](https://langfuse.com/integrations/frameworks/google-adk)
- [All integrations](https://langfuse.com/integrations)

### See your trace in Langfuse

After running your application, visit the Langfuse interface to view the trace you just created. _[(Example LangGraph trace in Langfuse)](https://cloud.langfuse.com/project/cloramnkj0002jz088vzn1ja4/traces/7d5f970573b8214d1ca891251e42282c)_

_[Video: Inspect a trace](https://static.langfuse.com/docs-videos/trace-new-ui.mp4): Trace detail of a RAG answer with the generation selected. Hover the cost and token values in the generation header to see the cost and usage breakdowns, expand the collapsed chat history, then select the retrieval span in the tree to see the context it returned._

_[What does a good trace look like?](best-practices.md)_

### Set up Topics (optional)

Once traces are flowing in, turn on [Topics](features/topics.md) to automatically group similar traces into named clusters. You can see what users ask for, how interactions go, and where your application struggles without reviewing traces by hand. There are other [next steps](#next-steps) you can explore, but Topics is usually the easiest and highest-value place to start.

  ![Topics treemap view showing clustered traces and trace summaries](../../assets/images/blog/introducing-topics/launch-thumbnail.jpg)

## Not seeing what you expected?

- [I have setup Langfuse, but I do not see any traces in the dashboard. How to solve this?](https://langfuse.com/faq/all/missing-traces)
- [Why are trace input and output empty?](https://langfuse.com/faq/all/empty-trace-input-and-output)
- [Why do I see HTTP requests or database queries in my Langfuse traces?](https://langfuse.com/faq/all/unwanted-http-database-spans)

[Ask another question](../ask-ai.md)

If your trace looks overly complicated or overwhelming, the tracing setup itself may need a second look. Compare it against our [best practices guide](best-practices.md).

<a id="next-steps"></a>
## Next steps

Now that your first trace is in Langfuse, learn to make sense of your traces by reading the chapter on [Monitoring in the Langfuse Academy](https://langfuse.com/academy/monitoring).

Or if you know exactly what you're looking for, here are the most common features:

- [Group traces into sessions for multi-turn applications](features/sessions.md)
- [Attribute traces to individual users](features/user-tracking.md)
- [Add attributes to your traces so you can filter them later](features/tags.md)
- [Track model usage and cost](features/token-and-cost-tracking.md)
- [Monitor application quality with scores](../evaluation/scores/overview.md)
- [Get notified when a metric crosses a threshold with alerts](features/alerts.md)
- [Analyze cost, latency, volume, and quality in custom dashboards](../metrics/features/custom-dashboards.md)

Take a look under [Features](overview.md#sidebar-folder-docs-observability-features) in the sidebar for guides on specific topics.
