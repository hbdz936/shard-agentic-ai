import argparse
from agent.graph import agent

def main():
    parser = argparse.ArgumentParser(description="Shard - AI Software Engineer")
    parser.add_argument("prompt", type=str, help="Describe the app you want to build")
    args = parser.parse_args()

    print(f"\n🚀 Building: {args.prompt}\n")

    result = agent.invoke(
        {"user_prompt": args.prompt},
        config={"recursion_limit": 50}
    )

    print("\n✅ Done! Check the 'generated_project' folder.\n")

if __name__ == "__main__":
    main()