import argparse
from olfactory_narrative.core import ScentGenerator, get_default_library

def main():
    parser = argparse.ArgumentParser(description="AI-Powered Olfactory Narrative Generator.")
    parser.add_argument("prompt", type=str, help="The narrative prompt to generate a scent from.")
    parser.add_argument("--num-components", type=int, default=3, help="Number of scent components to generate.")
    
    args = parser.parse_args()

    # Initialize with default library
    component_library = get_default_library()
    generator = ScentGenerator(component_library)

    scent_profile = generator.generate_scent_profile(args.prompt, args.num_components)
    description = generator.describe_scent(scent_profile)

    print("\n--- Olfactory Narrative ---")
    print(f"Prompt: {args.prompt}")
    print("\nGenerated Scent Profile:")
    if "error" in scent_profile:
        print(f"  Error: {scent_profile['error']}")
    else:
        for component in scent_profile.get("scent_profile", []):
            print(f"  - {component['name']} ({component['category']})")
    
    print("\nDescription:")
    print(description)
    print("--------------------------\n")

if __name__ == "__main__":
    main()
