# The Reset Order Semantic Data Architecture

## Overview

This document defines the semantic data architecture for The Reset Order platform, specifying exact index configurations, data relationships, and preparation guidelines. The architecture implements a multi-index strategy with specialized vector databases for different data types, all interconnected through a knowledge graph.

## Index Architecture

### 1. Recovery Directives Index

**Index Name:** `recovery-directives`

**Vector Configuration:**
```python
{
    "dimension": 60,
    "metric": "cosine",
    "pods": 1,
    "replicas": 1,
    "pod_type": "s1.x1"
}
```

**Vector Composition (60D):**
```
Dimensions 0-9:   Psychological Profile (diagnoses, traits)
Dimensions 10-19: Neurobiological State (dopamine, medications)
Dimensions 20-29: Environmental Context (triggers, support)
Dimensions 30-34: Dopamine Fitness (current health 0-100)
Dimensions 35-39: Motivation Readiness (0-10 scale)
Dimensions 40-44: Relapse Risk (low/medium/high encoding)
Dimensions 45-47: Directive Type (action/ritual/boundary)
Dimensions 48-55: Doctrine Layer (8-layer one-hot encoding)
Dimensions 56-59: Completion Status (pending/progress/complete/skip)
```

**Metadata Schema:**
```json
{
    "user_id": "string",
    "directive_id": "string",
    "directive_type": "string",
    "doctrine_layer": "string",
    "doctrine_id": "string",
    "status": "string",
    "relapse_risk": "string",
    "dopamine_fitness_range": "string",
    "created_at": "timestamp",
    "updated_at": "timestamp",
    "frequency": "string",
    "description": "string"
}
```

### 2. Story Content Index

**Index Name:** `story-content`

**Vector Configuration:**
```python
{
    "dimension": 50,
    "metric": "cosine",
    "pods": 1,
    "replicas": 1,
    "pod_type": "s1.x1"
}
```

**Vector Composition (50D):**
```
Dimensions 0-3:   Content Type (letter/script/arc/rally)
Dimensions 4-6:   Voice Persona (Coach/Founder/Other)
Dimensions 7-11:  Narrative Framework (journey phase)
Dimensions 12-14: Emotional Intensity (low/med/high)
Dimensions 15-19: Start Emotion (5D emotional state)
Dimensions 20-24: End Emotion (5D emotional state)
Dimensions 25-29: Trajectory Curve (shape encoding)
Dimensions 30-34: Momentum Shifts (whiplash encoding)
Dimensions 35-39: Recovery Metrics (days, streaks)
Dimensions 40-44: Recent Events (event type encoding)
Dimensions 45-49: User Emotional State (current mood)
```

**Metadata Schema:**
```json
{
    "story_id": "string",
    "user_id": "string",
    "content_type": "string",
    "voice": "string",
    "narrative_framework": "string",
    "journey_stage": "string",
    "emotional_trajectory": {
        "start": "string",
        "end": "string",
        "curve": "string"
    },
    "word_count": "integer",
    "created_at": "timestamp",
    "engagement_score": "float"
}
```

### 3. Knowledge Quantum Index

**Index Name:** `knowledge-quanta`

**Vector Configuration:**
```python
{
    "dimension": 50,
    "metric": "cosine",
    "pods": 1,
    "replicas": 2,  # Higher replication for core knowledge
    "pod_type": "s1.x1"
}
```

**Vector Composition (50D):**
```
Dimensions 0-2:   Source Type (document category)
Dimensions 3-5:   Author Authority (credibility level)
Dimensions 6-9:   Temporal Relevance (timeless/evolving/ephemeral)
Dimensions 10-17: Knowledge Layer (8-layer one-hot)
Dimensions 18-22: Information Density (sparse to dense)
Dimensions 23-27: Narrative Potential (story potential)
Dimensions 28-32: Emotional Intensity (content emotion)
Dimensions 33-37: Formality Level (casual to academic)
Dimensions 38-45: Layer Connections (cross-references)
Dimensions 46-49: Reference Strength (connection strength)
```

**Metadata Schema:**
```json
{
    "quantum_id": "string",
    "layer": "string",
    "source": "string",
    "author": "string",
    "status": "string",
    "cross_references": [
        {
            "id": "string",
            "layer": "string",
            "relationship": "string"
        }
    ],
    "chunk_method": "string",
    "created_at": "timestamp",
    "confidence_score": "float"
}
```

### 4. User Profile Index

**Index Name:** `user-profiles`

**Vector Configuration:**
```python
{
    "dimension": 75,
    "metric": "euclidean",  # Better for user similarity
    "pods": 1,
    "replicas": 1,
    "pod_type": "s1.x2"  # Higher performance for frequent queries
}
```

**Vector Composition (75D):**
```
Dimensions 0-1:   Age Range (bracket encoding)
Dimensions 2-4:   Occupation Type (professional category)
Dimensions 5-13:  Hero Journey Stage (9-stage one-hot)
Dimensions 14-18: Diagnoses (ADHD, anxiety, etc.)
Dimensions 19-23: Personality Traits (Big 5 encoding)
Dimensions 24-28: Archetype Alignment (target match)
Dimensions 29-33: Origin Story Themes (key themes)
Dimensions 34-38: Inner Demon Types (struggle categories)
Dimensions 39-43: Golden Self Attributes (aspirations)
Dimensions 44-48: Mentor Archetypes (guide types)
Dimensions 49-51: Living Situation (alone/family/etc)
Dimensions 52-55: Trigger Categories (environmental)
Dimensions 56-58: Support Strength (network quality)
Dimensions 59-62: Dopamine Fitness (current health)
Dimensions 63-66: Motivation Readiness (level)
Dimensions 67-70: Craving Intensity (current)
Dimensions 71-74: Relapse Risk (assessment)
```

**Metadata Schema:**
```json
{
    "user_id": "string",
    "first_name": "string",
    "journey_stage": {
        "stage": "string",
        "days_in_stage": "integer"
    },
    "archetype": "string",
    "primary_demons": ["string"],
    "golden_self": "string",
    "preferred_tone": "string",
    "days_sober": "integer",
    "created_at": "timestamp",
    "last_active": "timestamp",
    "risk_level": "string"
}
```

### 5. Visual Concept Index

**Index Name:** `visual-concepts`

**Vector Configuration:**
```python
{
    "dimension": 50,
    "metric": "cosine",
    "pods": 1,
    "replicas": 1,
    "pod_type": "s1.x1"
}
```

**Vector Composition (50D):**
```
Dimensions 0-4:   Design Modality (style encoding)
Dimensions 5-9:   Color Palette (scheme encoding)
Dimensions 10-12: Aspect Ratio (format encoding)
Dimensions 13-14: Mood (overall mood)
Dimensions 15-19: Scene Type (interior/exterior/abstract)
Dimensions 20-24: Lighting (style encoding)
Dimensions 25-29: Atmosphere (environmental feel)
Dimensions 30-34: Character Presence (types in scene)
Dimensions 35-39: Story Position (narrative arc location)
Dimensions 40-44: Emotional Tone (scene emotion)
Dimensions 45-49: Symbolic Elements (symbols present)
```

**Metadata Schema:**
```json
{
    "concept_id": "string",
    "story_id": "string",
    "scene_order": "integer",
    "design_style": "string",
    "color_palette": ["string"],
    "mood": "string",
    "aspect_ratio": "string",
    "generated_prompt": "string",
    "image_url": "string",
    "created_at": "timestamp"
}
```

## Graph Database Schema (Neo4j)

### Node Types

```cypher
// User Profile Node
CREATE (u:User {
    user_id: 'string',
    archetype: 'string',
    journey_stage: 'string',
    created_at: datetime()
})

// Directive Node
CREATE (d:Directive {
    id: 'string',
    type: 'string',
    description: 'string',
    status: 'string'
})

// Doctrine Node
CREATE (doc:Doctrine {
    id: 'string',
    name: 'string',
    layer: 'string',
    principles: ['string']
})

// Knowledge Quantum Node
CREATE (k:KnowledgeQuantum {
    id: 'string',
    layer: 'string',
    content: 'string',
    status: 'string'
})

// Story Content Node
CREATE (s:Story {
    id: 'string',
    type: 'string',
    voice: 'string',
    user_id: 'string'
})

// Visual Concept Node
CREATE (v:VisualConcept {
    id: 'string',
    story_id: 'string',
    scene_order: integer
})
```

### Relationship Types

```cypher
// User Relationships
(u:User)-[:HAS_DIRECTIVE]->(d:Directive)
(u:User)-[:AT_STAGE]->(stage:JourneyStage)
(u:User)-[:GENERATED_STORY]->(s:Story)
(u:User)-[:FITS_ARCHETYPE]->(a:Archetype)

// Directive Relationships
(d:Directive)-[:BASED_ON]->(doc:Doctrine)
(d:Directive)-[:REQUIRES]->(d2:Directive)
(d:Directive)-[:PRODUCES]->(o:Outcome)

// Knowledge Relationships
(k:KnowledgeQuantum)-[:REFERENCES]->(k2:KnowledgeQuantum)
(k:KnowledgeQuantum)-[:BELONGS_TO_LAYER]->(l:Layer)
(k:KnowledgeQuantum)-[:SUPPORTS]->(doc:Doctrine)

// Story Relationships
(s:Story)-[:USES_KNOWLEDGE]->(k:KnowledgeQuantum)
(s:Story)-[:FOLLOWS_FRAMEWORK]->(f:NarrativeFramework)
(s:Story)-[:HAS_VISUAL]->(v:VisualConcept)

// Cross-System Relationships
(d:Directive)-[:REFERENCED_IN]->(s:Story)
(k:KnowledgeQuantum)-[:INFORMS]->(d:Directive)
(v:VisualConcept)-[:ILLUSTRATES]->(k:KnowledgeQuantum)
```

## Data Preparation Guidelines

### 1. User Profile Preparation

**From Onboarding Video:**
```python
async def prepare_user_profile_vector(transcript: str, metadata: Dict) -> Dict:
    """
    Prepare user profile for indexing
    """
    # Step 1: Extract semantic elements
    analysis = await extract_user_narrative_elements(transcript)
    
    # Step 2: Normalize categorical data
    normalized_data = {
        "age_range": normalize_age(metadata.get("age")),
        "occupation_type": categorize_occupation(metadata.get("occupation")),
        "journey_stage": map_to_hero_journey(analysis.stage_indicators),
        "diagnoses": encode_diagnoses(metadata.get("diagnoses", [])),
        "personality_traits": extract_big_five(analysis.personality_markers)
    }
    
    # Step 3: Encode narrative elements
    narrative_encoding = {
        "origin_themes": vectorize_themes(analysis.origin_story),
        "demon_types": categorize_struggles(analysis.inner_demons),
        "golden_attributes": encode_aspirations(analysis.golden_self),
        "mentor_types": classify_mentors(analysis.mentor_figures)
    }
    
    # Step 4: Create vector
    vector = create_75d_user_vector(normalized_data, narrative_encoding)
    
    # Step 5: Prepare metadata
    metadata = {
        "user_id": generate_user_id(),
        "first_name": metadata.get("first_name"),
        "journey_stage": {
            "stage": normalized_data["journey_stage"],
            "days_in_stage": 0
        },
        "archetype": determine_archetype(analysis),
        "created_at": datetime.now().isoformat()
    }
    
    return {"vector": vector, "metadata": metadata}
```

### 2. Knowledge Quantum Preparation

**From Document Ingestion:**
```python
async def prepare_knowledge_quantum(chunk: str, doc_metadata: Dict) -> Dict:
    """
    Prepare knowledge chunk for indexing
    """
    # Step 1: Classify knowledge layer
    layer_classification = await classify_knowledge_layer(chunk)
    
    # Step 2: Analyze content characteristics
    content_analysis = {
        "information_density": calculate_info_density(chunk),
        "narrative_potential": assess_story_potential(chunk),
        "emotional_intensity": detect_emotional_content(chunk),
        "formality_level": determine_formality(chunk)
    }
    
    # Step 3: Extract cross-references
    references = await extract_cross_references(chunk, layer_classification.layer)
    
    # Step 4: Create vector
    vector = create_50d_knowledge_vector(
        doc_metadata, 
        layer_classification,
        content_analysis,
        references
    )
    
    # Step 5: Prepare metadata
    metadata = {
        "quantum_id": f"{layer_classification.layer}_{generate_id()}",
        "layer": layer_classification.layer,
        "source": doc_metadata["source"],
        "cross_references": [
            {"id": ref.id, "layer": ref.layer} 
            for ref in references
        ],
        "created_at": datetime.now().isoformat()
    }
    
    return {"vector": vector, "metadata": metadata}
```

### 3. Story Content Preparation

**From Generated Stories:**
```python
async def prepare_story_vector(story: Dict, user_profile: Dict) -> Dict:
    """
    Prepare generated story for indexing
    """
    # Step 1: Encode content type and voice
    content_encoding = {
        "type": encode_content_type(story["content_type"]),
        "voice": encode_voice_persona(story["voice"]),
        "framework": encode_narrative_framework(story["narrative_template"])
    }
    
    # Step 2: Extract emotional trajectory
    emotional_encoding = {
        "start": encode_emotion(story["emotional_trajectory"]["start_emotion"]),
        "end": encode_emotion(story["emotional_trajectory"]["end_emotion"]),
        "curve": encode_trajectory_curve(story["emotional_trajectory"]["curve"]),
        "shifts": encode_momentum_shifts(story["momentum_shifts"])
    }
    
    # Step 3: Encode recovery context
    context_encoding = {
        "metrics": normalize_recovery_metrics(story["recent_recovery_context"]),
        "events": encode_recent_events(story["recent_events"]),
        "state": encode_emotional_state(user_profile["real_time_state"]["mood"])
    }
    
    # Step 4: Create vector
    vector = create_50d_story_vector(
        content_encoding,
        emotional_encoding,
        context_encoding
    )
    
    # Step 5: Prepare metadata
    metadata = {
        "story_id": generate_story_id(),
        "user_id": user_profile["user_id"],
        "content_type": story["content_type"],
        "voice": story["voice"],
        "created_at": datetime.now().isoformat()
    }
    
    return {"vector": vector, "metadata": metadata}
```

### 4. Data Quality Guidelines

**Vector Normalization:**
```python
def normalize_vector(vector: np.ndarray) -> np.ndarray:
    """
    Normalize vectors to unit length for cosine similarity
    """
    norm = np.linalg.norm(vector)
    if norm > 0:
        return vector / norm
    return vector
```

**Categorical Encoding:**
```python
# Use consistent one-hot encoding for categories
JOURNEY_STAGES = {
    "call": [1,0,0,0,0,0,0,0,0],
    "threshold": [0,1,0,0,0,0,0,0,0],
    "ordeal": [0,0,1,0,0,0,0,0,0],
    # ... etc
}

# Use gradient encoding for ordinal values
def encode_intensity(value: int, max_val: int = 10) -> float:
    """Encode intensity on 0-1 scale"""
    return value / max_val
```

**Text Preprocessing:**
```python
def preprocess_text_for_embedding(text: str) -> str:
    """
    Prepare text for embedding generation
    """
    # Remove extra whitespace
    text = " ".join(text.split())
    
    # Preserve semantic markers
    text = preserve_semantic_markers(text)
    
    # Limit length for embedding models
    if len(text) > 8000:  # Token limit approximation
        text = smart_truncate(text, 8000)
    
    return text
```

## Index Management Best Practices

### 1. Batch Operations
```python
# Always batch upserts for efficiency
async def batch_upsert_vectors(index_name: str, vectors: List[Dict]):
    index = pinecone.Index(index_name)
    
    # Process in batches of 100
    for i in range(0, len(vectors), 100):
        batch = vectors[i:i+100]
        await index.upsert(vectors=batch, async_req=True)
```

### 2. Metadata Filtering
```python
# Use metadata filters to reduce search space
query_filters = {
    "journey_stage": {"$in": ["ordeal", "transformation"]},
    "relapse_risk": {"$ne": "low"},
    "created_at": {"$gte": "2024-01-01"}
}
```

### 3. Hybrid Search Strategy
```python
async def hybrid_search(query: str, user_context: Dict):
    # Vector search for semantic similarity
    vector_results = await vector_search(query)
    
    # Graph traversal for relationships
    graph_results = await graph_expansion(vector_results)
    
    # Metadata filtering for constraints
    filtered_results = apply_filters(graph_results, user_context)
    
    # Re-rank by multiple factors
    final_results = rerank_results(filtered_results)
    
    return final_results
```

## Data Lifecycle Management

### 1. Version Control
- Tag all vectors with `processing_version` in metadata
- Maintain backward compatibility when updating vector schemas
- Use A/B indexes for major schema changes

### 2. Data Freshness
- Update user profile vectors on state changes
- Refresh directive vectors when status changes
- Archive completed directives after 90 days
- Recompute story engagement scores weekly

### 3. Quality Monitoring
```python
# Monitor vector quality metrics
async def monitor_index_health(index_name: str):
    metrics = {
        "total_vectors": await get_vector_count(index_name),
        "dimension_consistency": await check_dimensions(index_name),
        "metadata_completeness": await validate_metadata(index_name),
        "orphaned_vectors": await find_orphaned_vectors(index_name)
    }
    return metrics
```

This semantic data architecture ensures efficient retrieval, maintains data quality, and enables the complex multi-modal queries required for personalized recovery content generation.