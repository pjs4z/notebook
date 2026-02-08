# Implementation Notes

## API Integration Patterns

### OpenAI Responses API Integration

All AI-powered features use the OpenAI Responses API for:

**Content Generation Services**:
```python
# Aura Service - Creative text generation
response = client.responses.create(
    model="gpt-4.1",  # Use gpt-4.1 for complex creative tasks
    input=f"Generate {content_type} in {persona} voice about {topic}",
    previous_response_id=context_id if continuing_conversation else None
)

# Brain Service - Knowledge synthesis  
response = client.responses.create(
    model="gpt-4.1-mini",  # Use mini for simpler knowledge retrieval
    input=f"Extract key insights about {query} from scientific literature",
    tools=[{"type": "web_search"}]  # Leverage hosted web search
)
```

**Multi-Modal Content Creation**:
```python
# Video storyboard generation with image analysis
response = client.responses.create(
    model="gpt-4.1",
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": "Create a video storyboard for this topic"},
                {"type": "input_image", "image_url": reference_image_url}
            ]
        }
    ],
    tools=[{"type": "web_search"}]
)
```

### Pinecone SDK v7.x Integration
All vector operations use the latest Pinecone SDK with gRPC:

**Knowledge Forge Operations**:
```python
# Canonization with batch upserts
from pinecone.grpc import PineconeGRPC as Pinecone

pc = Pinecone(api_key=PINECONE_API_KEY)
index = pc.Index("reset-mind-vectors", pool_threads=50)

# Batch upsert for performance
vectors_to_upsert = [
    {
        "id": f"{namespace}_{content_id}",
        "values": embedding_vector,
        "metadata": {
            "layer_type": namespace,
            "content_type": content_type,
            "semantic_signature": signature,
            "created_at": timestamp
        }
    }
]

index.upsert(vectors=vectors_to_upsert, namespace=namespace)
```

**Cross-Namespace Semantic Search**:
```python
# Query multiple knowledge layers simultaneously
results = index.query_namespaces(
    vector=query_embedding,
    namespaces=['dna_v1', 'brain_v1', 'aura_v1'],
    top_k=5,
    include_metadata=True,
    filter={"content_type": {"$eq": target_type}}
)

# Process results for content generation
context_chunks = [match.metadata for match in results.matches]
```

### Content Generation Request
```typescript
interface ContentGenerationRequest {
  persona: 'coach_bear' | 'founder' | 'brother';
  scenario: string;
  format: 'essay' | 'video_script' | 'social_post' | 'coaching_message';
  emotional_requirements: {
    beats: ('acknowledgment' | 'challenge' | 'hope' | 'triumph')[];
    overall_tone: 'tough_love' | 'empathetic' | 'inspirational';
  };
  retrieval_params: {
    use_legendary_only: boolean;
    max_sources: number;
    namespaces: string[];
  };
}
```

### Knowledge Query Interface
```typescript
interface KnowledgeQuery {
  topic: string;
  depth: 'summary' | 'detailed' | 'scientific';
  context: {
    user_stage?: string;
    specific_concerns?: string[];
    emotional_state?: string;
  };
  format: 'facts' | 'methodology' | 'evidence';
}
```

## Critical Implementation Notes

### OpenAI Integration - Responses API Only
**Important**: All OpenAI interactions use the **Responses API**, not the deprecated Completions API. The Responses API provides:

- **Stateful conversations**: No need to manage conversation history manually
- **Hosted tools integration**: Built-in web search and file search capabilities
- **Multi-turn interactions**: Handle complex workflows in single API calls
- **Forking capabilities**: Branch conversations at any point

```python
# Correct implementation using Responses API
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Basic content generation
response = client.responses.create(
    model="gpt-4.1",  # Use gpt-4.1 for complex tasks, gpt-4.1-mini for simple ones
    input="Generate coaching advice for someone struggling with dopamine addiction",
    tools=[{"type": "web_search"}]  # Can integrate web search directly
)

# Continue conversation with context maintained automatically
follow_up = client.responses.create(
    model="gpt-4.1",
    input="Make that advice more specific to stimulant addiction",
    previous_response_id=response.id  # Maintains full conversation context
)
```

### Pinecone Integration - Latest SDK v7.x
**Important**: Use Pinecone SDK v7.x with gRPC support for optimal performance:

```python
# Correct implementation using latest Pinecone SDK
from pinecone.grpc import PineconeGRPC as Pinecone
from pinecone import ServerlessSpec

# Initialize with gRPC for better performance
pc = Pinecone(api_key="YOUR_API_KEY")

# Create index with latest API
pc.create_index(
    name="reset-mind-vectors",
    dimension=1536,
    metric="cosine", 
    spec=ServerlessSpec(
        cloud="aws",
        region="us-east-1"
    )
)

# High-performance querying across namespaces
index = pc.Index(
    name="reset-mind-vectors",
    pool_threads=50  # Critical for performance
)

# Query multiple namespaces efficiently
results = index.query_namespaces(
    vector=embedding_vector,
    namespaces=['dna_v1', 'brain_v1', 'aura_v1'],
    top_k=10,
    include_metadata=True
)
```

---

This blueprint represents a revolutionary approach to scaling authentic human connection and transformation through technology. The Reset Mind doesn't just use AI as a tool—it embodies the founder's vision, values, and voice at every level, ensuring that as the platform grows, it never loses the soul that makes The Reset Order transformational.

The system is designed to be both deeply personal and massively scalable, turning the intimate moments of breakthrough and connection into a repeatable, reliable experience for thousands of users while maintaining the mythic narrative and authentic brotherhood that defines The Reset Order's unique approach to recovery.