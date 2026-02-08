# Knowledge Directory Structure

This document defines the directory structure for organizing knowledge files in alignment with the semantic tagging pipeline.

## Directory Structure

```
project-files/
└── knowledge-files/
    ├── 01-dna/                          # Layer 1: Mission & Philosophy
    │   ├── mission/                     # Core mission documents
    │   ├── philosophy/                  # Philosophical foundations
    │   ├── values/                      # Core values and principles
    │   └── manifesto/                   # Company manifestos
    │
    ├── 02-brain/                        # Layer 2: Strategy & Mechanisms
    │   ├── strategy/                    # Strategic documents
    │   ├── mechanisms/                  # Core mechanisms
    │   ├── frameworks/                  # Operational frameworks
    │   └── science/                     # Scientific backing
    │
    ├── 03-recovery-principles/          # Layer 3: Recovery Core
    │   ├── dopamine/                    # Dopamine science
    │   ├── narrative/                   # Narrative therapy
    │   ├── environment/                 # Environmental design
    │   └── methodology/                 # Recovery methodologies
    │
    ├── 04-daily-practice/               # Layer 4: Daily Implementation
    │   ├── rituals/                     # Daily rituals
    │   ├── exercises/                   # Practice exercises
    │   ├── tracking/                    # Progress tracking
    │   └── tools/                       # Implementation tools
    │
    ├── 05-aura/                         # Layer 5: Voice & Engagement
    │   ├── voice-guides/                # Voice documentation
    │   │   ├── founder/                 # Founder voice
    │   │   ├── coach-bear/              # Coach Bear voice
    │   │   └── clinical/                # Clinical voice
    │   ├── storytelling/                # Storytelling frameworks
    │   ├── copywriting/                 # Copywriting samples
    │   └── engagement/                  # Engagement strategies
    │
    ├── 06-services/                     # Layer 6: Service Integration
    │   ├── products/                    # Product descriptions
    │   ├── features/                    # Feature documentation
    │   ├── integrations/                # Service integrations
    │   └── user-experience/             # UX guidelines
    │
    ├── 07-telemetry/                    # Layer 7: Outcomes & Metrics
    │   ├── metrics/                     # Success metrics
    │   ├── case-studies/                # Case studies
    │   ├── testimonials/                # User testimonials
    │   └── research/                    # Outcome research
    │
    └── 08-user-profiles/                # Layer 8: User Understanding
        ├── archetypes/                  # User archetypes
        ├── journeys/                    # User journey maps
        ├── personas/                    # Detailed personas
        └── demographics/                # Demographic data
```

## Knowledge Type Mapping

Each directory maps to specific knowledge types in the semantic pipeline:

### Layer → Knowledge Type Mapping

```python
LAYER_TO_KNOWLEDGE_TYPE = {
    "01-dna": "principle",           # Core principles and philosophy
    "02-brain": "method",            # Strategic methods and frameworks
    "03-recovery-principles": "principle",  # Recovery principles
    "04-daily-practice": "method",   # Practical methods
    "05-aura": "narrative",          # Voice and storytelling
    "06-services": "data",           # Product/service data
    "07-telemetry": "insight",       # Insights from outcomes
    "08-user-profiles": "data"       # User data and profiles
}
```

### Subdirectory → Content Type Mapping

```python
SUBDIRECTORY_CONTENT_TYPES = {
    # Layer 5 specifics
    "voice-guides": "narrative",
    "storytelling": "narrative", 
    "copywriting": "story",          # Story content for semantic routing
    
    # Layer 7 specifics
    "case-studies": "story",
    "testimonials": "story",
    
    # General patterns
    "science": "data",
    "research": "data",
    "methodology": "method",
    "philosophy": "principle"
}
```

## File Organization Guidelines

1. **Existing Content Migration**
   - `company-dna/*` → `01-dna/philosophy/`
   - `methodology/*` → `03-recovery-principles/methodology/`
   - `science/*` → `02-brain/science/`
   - `storytelling-dna/*` → `05-aura/storytelling/`
   - `graphic-storytelling-dna/*` → `05-aura/storytelling/visual/`
   - `product-dna/*` → `06-services/products/`
   - `character-bibles/founder/*` → `05-aura/voice-guides/founder/`
   - `character-bibles/coach-bear/*` → `05-aura/voice-guides/coach-bear/`
   - `sample-copywriting/founder/*` → `05-aura/copywriting/founder/`
   - `sample-copywriting/coach-bear/*` → `05-aura/copywriting/coach-bear/`

2. **File Naming Conventions**
   - Use descriptive names with hyphens: `recovery-philosophy-overview.md`
   - Include version if applicable: `voice-guide-v2.md`
   - Prefix with date for time-sensitive content: `2024-01-strategy-update.md`

3. **Metadata Headers**
   Each file should include a metadata header:
   ```markdown
   ---
   layer: 05-aura
   knowledge_type: narrative
   voice: founder
   version: 1.0
   last_updated: 2024-01-15
   ---
   ```

## Semantic Routing Logic

The ingestion pipeline will:

1. **Detect Layer from Path**
   ```python
   def get_layer_from_path(file_path):
       # Extract layer from path structure
       parts = Path(file_path).parts
       for part in parts:
           if part.startswith(('01-', '02-', '03-', '04-', '05-', '06-', '07-', '08-')):
               return part
       return None
   ```

2. **Determine Knowledge Type**
   ```python
   def get_knowledge_type(file_path):
       layer = get_layer_from_path(file_path)
       subdirectory = get_subdirectory(file_path)
       
       # Check subdirectory overrides first
       if subdirectory in SUBDIRECTORY_CONTENT_TYPES:
           return SUBDIRECTORY_CONTENT_TYPES[subdirectory]
       
       # Fall back to layer mapping
       return LAYER_TO_KNOWLEDGE_TYPE.get(layer, "insight")
   ```

3. **Route to Appropriate Index**
   - `story` → `story-content` index
   - `principle` → `knowledge-quanta` index
   - `method` → `knowledge-quanta` index
   - `insight` → `knowledge-quanta` index
   - `data` → `knowledge-quanta` index
   - `narrative` → `story-content` index

This structure ensures:
- Clear semantic organization
- Automatic knowledge type detection
- Proper routing to vector indexes
- Scalable content management
- Alignment with the 8-layer architecture