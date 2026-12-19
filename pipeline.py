from agents import (
    build_web_scraper_agent,
    build_web_search_agent,
    critic_chain,
    writer_chain,
)


def run_research_pipeline(topic: str) -> dict:
  state: dict = {}

  # Step 1: Search agent
  print("\n" + "=" * 50)
  print("Step 1: Search agent is working...")
  print("=" * 50)

  search_agent = build_web_search_agent()
  search_result = search_agent.invoke({
      "messages": [
          (
              "user",
              f"Find relevant information about recent developments on the topic: '{topic}'",
          )
      ]
  })
  state["search_result"] = search_result["messages"][-1].content
  print("\nSearch Result:\n", state["search_result"])

  # Step 2: Scraper agent
  print("\n" + "=" * 50)
  print("Step 2: Scraper agent is working...")
  print("=" * 50)

  scraper_agent = build_web_scraper_agent()
  scraper_result = scraper_agent.invoke({
      "messages": [(
          "user",
          (
              f"Extract the relevant information from the search result for: '{topic}'. "
              "Pick the most relevant URLs from the search result and scrape their content.\n\n"
              f"Search results: {state['search_result'][:1500]}"
          ),
      )]
  })
  state["scraped_content"] = scraper_result["messages"][-1].content
  print("\nScraper Result:\n", state["scraped_content"])

  # Step 3: Writer chain
  print("\n" + "=" * 50)
  print("Step 3: Writer chain is working...")
  print("=" * 50)

  research_combined = (
      f"Search Results:\n{state['search_result']}\n\n"
      f"Scraped Content:\n{state['scraped_content']}"
  )

  state["report"] = writer_chain.invoke({
      "topic": topic,
      "research": research_combined,
  })
  print("\nFinal Report:\n", state["report"])

  # Step 4: Critic chain
  print("\n" + "=" * 50)
  print("Step 4: Critic chain is reviewing the report...")
  print("=" * 50)

  state["feedback"] = critic_chain.invoke({"report": state["report"]})
  print("\nCritic Feedback:\n", state["feedback"])

  return state


if __name__ == "__main__":
  topic = input("Enter the topic for research: ")
  result = run_research_pipeline(topic)