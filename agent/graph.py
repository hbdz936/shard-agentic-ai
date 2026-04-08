from dotenv import load_dotenv
from langgraph.graph import StateGraph,END

load_dotenv()
from langchain_groq import ChatGroq
from agent.prompts import *
from agent.states import *
from agent.tools import *

llm = ChatGroq(model="llama-3.3-70b-versatile")

#PROMPT FOR PLANNER NODE
def planner_agent(state: dict) -> dict:
    users_prompt = state["user_prompt"]
    resp = llm.with_structured_output(Plan).invoke(planner_prompt(users_prompt))
    if resp is None:
        raise ValueError("Planner did not return a valid response.")
    return {"plan": resp}

def architect_agent(state: dict) -> dict:
    plan: Plan = state["plan"]
    resp = llm.with_structured_output(TaskPlan).invoke(architect_prompt(plan))
    if resp is None:
        raise ValueError("Planner did not return a valid response.")

    resp.plan = plan #this is where configDict comes in use
    return {"task_plan": resp}

def coder_agent(state: dict) -> dict:
    coder_state = state.get("coder_state")
    if coder_state is None:
        coder_state = CoderState(task_plan=state["task_plan"],current_step_idx=0)

    steps = coder_state.task_plan.implementation_steps
    if coder_state.current_step_idx>=len(steps):
        return{"coder_state": coder_state,"status":"DONE"}

    current_task = steps[coder_state.current_step_idx]

    existing_content = read_file.run(current_task.filepath)
    content_section = f"Existing content:\n{existing_content}\n" if existing_content.strip() else ""

    user_prompt = (
        f"Task: {current_task.task_description}\n"
        f"File: {current_task.filepath}\n"
        f"{content_section}"
        "Write ONLY the code needed for this specific task. "
        "Keep output concise. Use write_file to save."
    )

    system_prompt = coder_system_prompt()
    coder_tools = [read_file, write_file, list_files, get_current_directory]

    from langchain.agents import create_agent
    react_agent = create_agent(
        model=llm,
        tools=coder_tools
    )
    try:
        react_agent.invoke({
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ]
        })
    except Exception as e:
        print(f"[coder] Step {coder_state.current_step_idx} failed: {e}")
        # optionally retry or skip

    coder_state.current_step_idx += 1
    return {"coder_state": coder_state}

graph = StateGraph(dict)
graph.add_node("planner",planner_agent)
graph.add_node("architect",architect_agent)
graph.add_node("coder",coder_agent)

graph.add_edge("planner","architect")
graph.add_edge("architect","coder")
graph.add_conditional_edges(
    "coder",
    lambda s: END if s.get("status") == "DONE" else "coder",
    {END: END, "coder": "coder"}
)

graph.set_entry_point("planner")

agent = graph.compile()
if __name__ == "__main__":
    result = agent.invoke({"user_prompt": "Build a colourful modern todo app in html css and js"},
                          {"recursion_limit": 100})
    print("Final State:", result)