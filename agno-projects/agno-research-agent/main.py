from agent import create_research_agent

def main():
    agent = create_research_agent()

    topic = input("Enter research topic: ")

    print("\n Researching...\n")
    response = agent.run(topic)

    print(response.content)

if __name__ == "__main__":
    main()