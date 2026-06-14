from typing import List, Dict, Any
import random

class ScentGenerator:
    def __init__(self, component_library: Dict[str, List[str]]):
        self.component_library = component_library

    def generate_scent_profile(self, prompt: str, num_components: int = 3) -> Dict[str, Any]:
        """Generates a scent profile based on a narrative prompt."""
        if not prompt:
            return {"error": "Prompt cannot be empty."}

        # Simple keyword extraction for demonstration. A real AI would be more complex.
        keywords = prompt.lower().split()
        
        generated_components = []
        for _ in range(num_components):
            category = random.choice(list(self.component_library.keys()))
            if self.component_library[category]:
                component = random.choice(self.component_library[category])
                generated_components.append({"category": category, "name": component})
            else:
                # Fallback if a category is empty
                generated_components.append({"category": category, "name": "Unknown Essence"})

        return {"prompt": prompt, "scent_profile": generated_components}

    def describe_scent(self, scent_profile: Dict[str, Any]) -> str:
        """Assigns evocative descriptive language to a generated scent."""
        if "error" in scent_profile:
            return scent_profile["error"]

        prompt = scent_profile.get("prompt", "an abstract concept")
        components = scent_profile.get("scent_profile", [])

        if not components:
            return f"A faint, unidentifiable whisper, perhaps related to {prompt}."

        description_parts = []
        description_parts.append(f"Inspired by {prompt}, this scent unfolds:")

        for component in components:
            category = component.get("category", "mysterious")
            name = component.get("name", "ethereal note")
            
            # Simple descriptive mapping. A real AI would be more nuanced.
            if category == "floral":
                adj = random.choice(["delicate", "heady", "wild", "fragrant"])
            elif category == "woody":
                adj = random.choice(["earthy", "resinous", "ancient", "smoky"])
            elif category == "spicy":
                adj = random.choice(["warm", "pungent", "exotic", "sharp"])
            elif category == "fruity":
                adj = random.choice(["sweet", "tart", "juicy", "sun-ripened"])
            elif category == "aquatic":
                adj = random.choice(["fresh", "bracing", "salty", "misty"])
            else:
                adj = random.choice(["subtle", "elusive", "intriguing", "phantom"])
            
            description_parts.append(f"- A {adj} hint of {name} ({category}).")

        description_parts.append("A complex aroma that evokes distant lands and forgotten dreams.")
        return " ".join(description_parts)

def get_default_library() -> Dict[str, List[str]]:
    """Provides a default, customizable scent component library."""
    return {
        "floral": ["rose", "jasmine", "lavender", "lily", "violet"],
        "woody": ["sandalwood", "cedarwood", "pine", "oakmoss", "vetiver"],
        "spicy": ["cinnamon", "clove", "cardamom", "ginger", "pepper"],
        "fruity": ["apple", "berry", "citrus", "peach", "plum"],
        "aquatic": ["sea salt", "ozone", "rain", "dew", "ocean breeze"],
        "oriental": ["amber", "musk", "vanilla", "incense", "patchouli"],
        "herbal": ["mint", "rosemary", "sage", "thyme", "basil"]
    }
