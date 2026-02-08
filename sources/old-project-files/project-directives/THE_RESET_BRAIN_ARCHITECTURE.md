# The Reset Brain - Cognitive Backend Architecture

## Overview

The Reset Brain is the intelligent cognitive backend system powering The Reset Order platform. It consists of three interconnected engines that work together to deliver personalized, emotionally-aware recovery support through a 70-dimensional semantic understanding of addiction recovery.

```mermaid
graph TB
    subgraph "The Reset Brain"
        subgraph "Core Engines"
            RSE[Reset Stories Engine<br/>Narrative Generation]
            RKE[Reset Knowledge Engine<br/>Semantic Understanding]
            RRE[Reset Recovery Engine<br/>Directive Management]
        end
        
        subgraph "Shared Infrastructure"
            VS[Vector Storage<br/>70D Semantic Space]
            KG[Knowledge Graph<br/>Relationships]
            CS[Cache Layer<br/>Redis]
        end
    end
    
    subgraph "Frontend Applications"
        WEB[Next.js Web App]
        MOB[Mobile App]
        CHAT[Chatbot Interface]
    end
    
    subgraph "External Services"
        AI[OpenAI GPT-4]
        PC[Pinecone Vector DB]
        NEO[Neo4j Graph DB]
    end
    
    WEB --> RSE
    WEB --> RRE
    MOB --> RSE
    MOB --> RRE
    CHAT --> RSE
    
    RSE <--> RKE
    RRE <--> RKE
    RSE <--> RRE
    
    RKE --> VS
    RKE --> KG
    RSE --> CS
    RRE --> CS
    
    RSE --> AI
    VS --> PC
    KG --> NEO
```

## The Three Engines

### 1. Reset Stories Engine (✅ Built)
**Purpose**: Generates emotionally-intelligent narratives and recovery content

**Key Features**:
- Emotional trajectory system (4D: elevation, valence, tension, clarity)
- Voice consistency management (Founder, Coach Bear, etc.)
- Story type templates (daily letters, recovery narratives, crisis intervention)
- Quality validation and metrics

**API Endpoints**:
```
POST /generate         - Generate single story
POST /generate-batch   - Batch generation
GET  /metrics         - Performance metrics
```

### 2. Reset Knowledge Engine (🚧 To Build)
**Purpose**: Semantic understanding and retrieval of recovery knowledge

**Planned Features**:
- 70-dimensional vector system
- Multi-level chunking (foundational, contextual, micro)
- Cross-modal retrieval (recovery + visual + narrative)
- Knowledge canonization workflow
- Relationship mapping

**Planned API**:
```
POST /ingest          - Ingest new knowledge
POST /retrieve        - Semantic search
GET  /quantum/{id}    - Get knowledge quantum
POST /canonize        - Approve knowledge
```

### 3. Reset Recovery Engine (🚧 To Build)
**Purpose**: Manages recovery directives and real-time coaching

**Planned Features**:
- Directive generation and tracking
- Recovery state management
- Real-time intervention system
- Progress tracking
- Relapse risk assessment

**Planned API**:
```
POST /directive/generate  - Create new directive
PUT  /directive/status    - Update completion
GET  /user/state         - Get recovery state
POST /intervention       - Crisis intervention
```

## Unified 70-Dimensional Vector System

The Reset Brain uses a shared semantic space across all engines:

```python
# Dimension allocation across The Reset Brain
VECTOR_DIMENSIONS = {
    # Recovery dimensions (28D) - Used by all engines
    "recovery_layer": 8,        # 8-layer architecture
    "recovery_pillars": 5,      # 5 core pillars
    "recovery_metrics": 15,     # Various recovery metrics
    
    # Visual/Narrative dimensions (25D) - Stories + Knowledge
    "visual_style": 10,         # Visual characteristics
    "narrative_elements": 15,   # Story elements
    
    # Emotional dimensions (17D) - Stories + Recovery
    "emotional_state": 4,       # 4D emotion model
    "emotional_trajectory": 8,  # Trajectory encoding
    "cognitive_patterns": 5     # Thinking patterns
}
# Total: 70 dimensions
```

## Integration Architecture

### Inter-Engine Communication

```python
# Example: Stories Engine requesting knowledge from Knowledge Engine
class StoriesEngine:
    async def generate_story(self, request: StoryRequest):
        # 1. Get relevant knowledge
        knowledge = await self.knowledge_engine.retrieve({
            "theme": request.theme,
            "emotional_state": request.emotional_arc[0],
            "recovery_stage": request.recovery_context.stage
        })
        
        # 2. Get active directives from Recovery Engine
        directives = await self.recovery_engine.get_directives(
            user_id=request.user_id,
            context="story_generation"
        )
        
        # 3. Generate story with context
        story = await self._generate_with_context(
            request, knowledge, directives
        )
        
        # 4. Update Recovery Engine with generated content
        await self.recovery_engine.record_content(
            user_id=request.user_id,
            content_type="story",
            content_id=story.id
        )
        
        return story
```

### Shared Services

All engines share common infrastructure:

1. **Vector Storage** (Pinecone)
   - Single 70D index: `the-reset-brain`
   - Namespaces: `stories`, `knowledge`, `recovery`

2. **Knowledge Graph** (Neo4j)
   - Nodes: Users, Directives, Stories, Knowledge, Concepts
   - Relationships: GENERATES, REFERENCES, FOLLOWS, ACHIEVES

3. **Cache Layer** (Redis)
   - Shared cache with prefixes: `brain:stories:`, `brain:knowledge:`, `brain:recovery:`

4. **Metrics Collection**
   - Unified metrics dashboard
   - Cross-engine performance tracking

## API Gateway Pattern

The Reset Brain exposes a unified API gateway:

```yaml
# API Gateway Routes
/brain/
  /stories/
    /generate
    /batch
    /analyze
  /knowledge/
    /search
    /ingest
    /quantum/{id}
  /recovery/
    /directives
    /state
    /intervention
  /unified/
    /generate-with-context  # Uses all engines
    /user-journey          # Complete user state
```

## Deployment Architecture

```yaml
# docker-compose.yml
version: '3.8'

services:
  # The Reset Brain Services
  brain-gateway:
    image: reset-brain/gateway
    ports:
      - "8080:8080"
    environment:
      - STORIES_URL=http://stories-engine:8000
      - KNOWLEDGE_URL=http://knowledge-engine:8001
      - RECOVERY_URL=http://recovery-engine:8002
  
  stories-engine:
    image: reset-brain/stories-engine
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - REDIS_URL=redis://redis:6379
      - KNOWLEDGE_ENGINE_URL=http://knowledge-engine:8001
      - RECOVERY_ENGINE_URL=http://recovery-engine:8002
  
  knowledge-engine:
    image: reset-brain/knowledge-engine
    environment:
      - PINECONE_API_KEY=${PINECONE_API_KEY}
      - NEO4J_URL=bolt://neo4j:7687
  
  recovery-engine:
    image: reset-brain/recovery-engine
    environment:
      - POSTGRES_URL=postgresql://postgres:5432/recovery
      - REDIS_URL=redis://redis:6379
  
  # Shared Infrastructure
  redis:
    image: redis:7-alpine
    
  neo4j:
    image: neo4j:5
    environment:
      - NEO4J_AUTH=neo4j/password
    
  postgres:
    image: postgres:15
    environment:
      - POSTGRES_DB=recovery
      - POSTGRES_PASSWORD=password
```

## Development Workflow

### Local Development
```bash
# Start The Reset Brain
cd the-reset-brain
docker-compose up

# Run individual engines
cd reset-stories-engine && python api/main.py
cd reset-knowledge-engine && python api/main.py
cd reset-recovery-engine && python api/main.py
```

### Testing Inter-Engine Communication
```python
# Integration test example
async def test_full_brain_integration():
    # 1. Ingest knowledge
    await knowledge_engine.ingest({
        "content": "Recovery principle about morning routines",
        "source": "clinical_research"
    })
    
    # 2. Create recovery directive
    directive = await recovery_engine.create_directive({
        "type": "morning_routine",
        "user_id": "test_user"
    })
    
    # 3. Generate story using both
    story = await stories_engine.generate({
        "theme": "morning routine importance",
        "include_directives": True
    })
    
    # Verify integration
    assert directive.id in story.included_directives
    assert "morning routine" in story.content
```

## Next Implementation Steps

1. **Build Reset Knowledge Engine**
   - Implement vector storage system
   - Create ingestion pipeline
   - Build retrieval mechanisms

2. **Build Reset Recovery Engine**
   - Design directive schema
   - Implement state tracking
   - Create intervention system

3. **Create Brain Gateway**
   - Unified API interface
   - Request routing
   - Authentication/authorization

4. **Integration Testing**
   - Cross-engine communication
   - Performance optimization
   - Error handling

## Benefits of The Reset Brain Architecture

1. **Modularity**: Each engine can be developed, deployed, and scaled independently
2. **Intelligence**: Shared semantic understanding across all components
3. **Consistency**: Unified vector space ensures philosophical alignment
4. **Performance**: Caching and optimized retrieval across engines
5. **Extensibility**: Easy to add new engines or capabilities
6. **Maintainability**: Clear separation of concerns

The Reset Brain serves as the cognitive backbone for The Reset Order platform, providing intelligent, context-aware, and emotionally-resonant support for users on their recovery journey.