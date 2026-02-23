from graphs.main_graph import build_graph
 
def main():
    app = build_graph()
    topic = input("Enter topic for deep mapping: ")
 
    state = {"topic": topic}
    final_state = app.invoke(state)
 
    print("\n=== OUTLINE ===\n")
    print(final_state["outline"])
 
if __name__ == "__main__":
    main()