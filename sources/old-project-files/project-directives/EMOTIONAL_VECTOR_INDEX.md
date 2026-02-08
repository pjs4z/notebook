# Emotional & Cognitive Vector Tagging System

## Core Philosophy
We tag writing samples not for WHAT they say, but for HOW they move through emotional and cognitive space. A paragraph about cooking could have the same emotional vector as one about recovery - what matters is the journey from A to B, the tension patterns, the cognitive pivots.

## Emotional Vector Components

### 1. Emotional Starting Point (ESP)
Where does this passage begin emotionally?
- **Elevation**: High energy vs. low energy (1-10)
- **Valence**: Positive vs. negative (-5 to +5)
- **Tension**: Relaxed vs. wound tight (1-10)
- **Clarity**: Certain vs. confused (1-10)

### 2. Emotional End Point (EEP)
Where does it land?
- Same four dimensions as starting point
- Allows us to map the journey

### 3. Emotional Trajectory Pattern
The shape of the journey:
- **Linear Rise**: Steady build (inspirational climb)
- **Linear Fall**: Steady descent (into darkness)
- **V-Shape**: Down then up (despair to hope)
- **Inverted-V**: Up then down (setup then gut punch)
- **Plateau-Drop**: Sustained then sudden fall (rug pull)
- **Oscillating**: Back and forth (wrestling with truth)
- **Explosive**: Sudden spike (revelation moment)

### 4. Emotional Velocity
How fast do we move through emotional space?
- **Glacial**: Very slow emotional movement
- **Steady**: Consistent pacing
- **Accelerating**: Building speed
- **Whiplash**: Extremely fast shifts

## Cognitive Vector Components

### 1. Cognitive Moves
What mental operations does the writing perform?
- **Setup-Payoff**: Establishes expectation, then delivers/subverts
- **Zoom In-Out**: Specific detail to universal truth (or reverse)
- **Compare-Contrast**: Juxtaposition for effect
- **Build-Release**: Accumulation of tension then relief
- **Question-Answer**: Poses then resolves (or leaves hanging)
- **List-Synthesis**: Multiple examples to unified insight
- **Story-Lesson**: Narrative to principle extraction
- **Abstract-Concrete**: Theory to example (or reverse)

### 2. Cognitive Complexity
How much mental work required?
- **Density**: Ideas per sentence (1-10)
- **Layers**: Single meaning vs. multiple readings (1-5)
- **Abstraction**: Concrete vs. conceptual (1-10)
- **Connectivity**: Standalone vs. requires context (1-10)

### 3. Cognitive Rhythm
The pattern of mental engagement:
- **Staccato**: Short, punchy thoughts
- **Flowing**: Long, connected ideas
- **Alternating**: Mix of short and long
- **Building**: Increasing complexity
- **Cascading**: One thought triggering next

## Language Pattern Components

### 1. Sentence Dynamics
- **Length Variation**: Monotone vs. highly varied
- **Opening Patterns**: How sentences begin
- **Closing Patterns**: How sentences land
- **Transition Styles**: How sentences connect

### 2. Linguistic Devices
- **Repetition Patterns**: Words, structures, sounds
- **Contrast Markers**: But, yet, however usage
- **Intensifiers**: Really, truly, absolutely patterns
- **Hedging**: Maybe, perhaps, might patterns
- **Direct Address**: You, we, I ratios

### 3. Energy Signatures
- **Momentum**: Does it accelerate or decelerate?
- **Punctuation Energy**: Periods vs. questions vs. exclamations
- **White Space**: Dense paragraphs vs. breathing room
- **Word Energy**: Active vs. passive voice

## Vector Tagging Schema

```json
{
  "passage_id": "unique_identifier",
  "source": "twain_jumping_frog_p3",
  
  "emotional_vector": {
    "starting_point": {
      "elevation": 6,
      "valence": 0,
      "tension": 7,
      "clarity": 8
    },
    "end_point": {
      "elevation": 3,
      "valence": -2,
      "tension": 9,
      "clarity": 3
    },
    "trajectory_pattern": "plateau_drop",
    "velocity": "whiplash",
    "total_distance": 12.5,  // Calculated from vector math
    "key_turns": [
      {
        "position": 0.7,
        "turn_type": "revelation",
        "intensity": 8
      }
    ]
  },
  
  "cognitive_vector": {
    "primary_moves": ["setup_payoff", "build_release"],
    "secondary_moves": ["story_lesson"],
    "complexity": {
      "density": 6,
      "layers": 3,
      "abstraction": 4,
      "connectivity": 2
    },
    "rhythm": "building",
    "payoff_timing": 0.8  // Where in passage the payoff hits
  },
  
  "language_patterns": {
    "sentence_dynamics": {
      "avg_length": 18,
      "variation_coefficient": 0.7,
      "shortest": 3,
      "longest": 47,
      "opening_variety": 8,
      "closing_variety": 6
    },
    "key_devices": [
      "repetition_for_emphasis",
      "fragment_for_impact",
      "list_for_accumulation"
    ],
    "energy_signature": "accelerating_to_crash",
    "voice_markers": [
      "conversational_setup",
      "philosophical_pivot",
      "vernacular_punch"
    ]
  },
  
  "utility_tags": {
    "best_for": [
      "building_false_security",
      "delivering_harsh_truth",
      "subverting_expectations"
    ],
    "emotional_use_cases": [
      "comfort_to_discomfort",
      "certainty_to_confusion",
      "casual_to_profound"
    ],
    "avoid_when": [
      "need_steady_inspiration",
      "fragile_emotional_state"
    ]
  },
  
  "signature_elements": {
    "opening_move": "Casual observation that seems harmless",
    "development": "Steady accumulation of detail",
    "turn": "Single word or phrase that reframes everything",
    "landing": "Leave reader in the emotional crater"
  }
}
```

## Example: Twain on Human Nature

**Original Text:**
"Everyone is a moon, and has a dark side which he never shows to anybody. We are always on stage, even when we are alone in our bedrooms with the door shut and the curtains drawn. The finest clothing made is a person's own skin, but, of course, society demands something more than this."

**Emotional Vector Analysis:**
- Start: Elevation 5, Valence 0, Tension 3, Clarity 6
- End: Elevation 4, Valence -1, Tension 6, Clarity 9
- Pattern: Oscillating with philosophical deepening
- Velocity: Steady

**Cognitive Vector:**
- Primary Moves: Abstract-Concrete, Compare-Contrast
- Complexity: High layers (3-4 readings possible)
- Rhythm: Flowing philosophical

**Why This Matters:**
This pattern could be perfect for discussing addiction masks - same emotional movement, different content.

## Example: Michael Lewis on Value

**Original Text:**
"The market for baseball players was so inefficient, and the general grasp of sound baseball strategy so weak, that superior management could run circles around taller piles of cash. 'Poor teams,' Beane replied, 'are forced to make better decisions.'"

**Emotional Vector Analysis:**
- Start: Elevation 4, Valence -1, Tension 5, Clarity 7
- End: Elevation 7, Valence +3, Tension 3, Clarity 10
- Pattern: V-Shape (problem to insight)
- Velocity: Steady with acceleration at quote

**Cognitive Vector:**
- Primary Moves: Setup-Payoff, Abstract-Concrete
- Complexity: Moderate density, high connectivity
- Rhythm: Building to crystallization

**Why This Matters:**
This pattern - constraint leading to innovation - maps perfectly to recovery narratives.

## Retrieval Queries

### Query by Emotional Shape
"Find passages that move from high tension to release"
```python
query = {
    "emotional_vector.starting_point.tension": {"$gte": 7},
    "emotional_vector.end_point.tension": {"$lte": 3},
    "emotional_vector.trajectory_pattern": {"$in": ["v_shape", "plateau_drop"]}
}
```

### Query by Cognitive Pattern
"Find setup-payoff examples with whiplash timing"
```python
query = {
    "cognitive_vector.primary_moves": "setup_payoff",
    "cognitive_vector.payoff_timing": {"$gte": 0.7},
    "emotional_vector.velocity": "whiplash"
}
```

### Query by Utility
"Find patterns for delivering hard truths"
```python
query = {
    "utility_tags.best_for": "delivering_harsh_truth",
    "emotional_vector.valence_shift": {"$lte": -3}
}
```

## Implementation Strategy

### 1. Initial Tagging
```python
def tag_passage(text: str) -> EmotionalVector:
    # Analyze emotional movement
    sentences = split_sentences(text)
    
    # Track emotional state per sentence
    emotional_states = []
    for sentence in sentences:
        state = analyze_emotional_state(sentence)
        emotional_states.append(state)
    
    # Calculate trajectory
    trajectory = calculate_trajectory(emotional_states)
    
    # Identify cognitive moves
    cognitive_patterns = identify_cognitive_patterns(text)
    
    return EmotionalVector(
        starting_point=emotional_states[0],
        end_point=emotional_states[-1],
        trajectory=trajectory,
        cognitive_moves=cognitive_patterns
    )
```

### 2. Pattern Matching for Essay Generation
```python
def find_emotional_templates(target_emotion_journey):
    # I need to move from nostalgia (8,+3) to regret (4,-4)
    similar_patterns = retrieve_vectors(
        start_range={"elevation": [6,10], "valence": [2,5]},
        end_range={"elevation": [2,6], "valence": [-5,-2]},
        trajectory_pattern=["inverted_v", "linear_fall"]
    )
    
    return similar_patterns
```

### 3. Language Pattern Extraction
```python
def extract_language_patterns(passage):
    # How does this passage create its emotional effect?
    patterns = {
        "opening_technique": analyze_opening(passage),
        "momentum_builders": find_momentum_devices(passage),
        "turn_mechanics": identify_turn_points(passage),
        "landing_style": analyze_closure(passage)
    }
    
    return patterns
```

## The Power of This Approach

1. **Topic-Agnostic**: Twain writing about frogs can teach us about addiction storytelling
2. **Emotional Precision**: Find exact emotional journeys regardless of content
3. **Cognitive Templates**: Learn HOW great writers think on the page
4. **Language Mining**: Extract specific techniques for creating effects

This system treats writing samples as **emotional and cognitive sheet music** - we're learning the melodies and harmonies that create specific feelings, regardless of the lyrics.

When you need to write about hitting rock bottom, you don't search for "addiction" - you search for passages that create the emotional journey from "false confidence" to "crushing realization." The topic is irrelevant; the emotional vector is everything.