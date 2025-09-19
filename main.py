from typing import TypedDict, List, Dict
from datetime import datetime, timedelta
from langgraph.graph import StateGraph, START, END

class StudentScheduleState(TypedDict):
    math_hours: float
    history_hours: float
    coding_hours: float
    total_hours: float
    order: List[str]
    fits: bool
    suggestions: List[str]
    schedule: List[Dict[str, str]]

def get_user_inputs(state: StudentScheduleState) -> StudentScheduleState:
    def get_valid_hours(prompt: str) -> float:
        while True:
            try:
                hours = float(input(prompt))
                if hours < 0:
                    raise ValueError("Hours cannot be negative")
                return hours
            except ValueError as e:
                print(f"Invalid input: {e}. Please try again.")

    state['math_hours'] = get_valid_hours("Math hours: ")
    state['history_hours'] = get_valid_hours("History hours: ")
    state['coding_hours'] = get_valid_hours("Coding hours: ")
    state['total_hours'] = state['math_hours'] + state['history_hours'] + state['coding_hours']
    return state

def decide_order(state: StudentScheduleState) -> StudentScheduleState:
    tasks = [('math', state['math_hours']), ('history', state['history_hours']), ('coding', state['coding_hours'])]
    sorted_tasks = sorted(tasks, key=lambda x: x[1])  # shortest first
    state['order'] = [t[0] for t in sorted_tasks]
    return state

def check_time_fit(state: StudentScheduleState) -> StudentScheduleState:
    state['fits'] = state['total_hours'] <= 8
    if not state['fits']:
        # defer the longest
        longest = min(state['order'], key=lambda t: state[f'{t}_hours'])
        state['suggestions'] = [longest]
    else:
        state['suggestions'] = []
    return state

def generate_schedule(state: StudentScheduleState) -> StudentScheduleState:
    if not state['fits']:
        # remove deferred tasks
        for s in state['suggestions']:
            if s in state['order']:
                state['order'].remove(s)
    start_time = datetime.now().replace(hour=9, minute=0, second=0, microsecond=0)
    schedule = []
    current_time = start_time
    for task in state['order']:
        hours = state[f'{task}_hours']
        end_time = current_time + timedelta(hours=hours)
        schedule.append({
            'task': task,
            'start': current_time.strftime('%H:%M'),
            'end': end_time.strftime('%H:%M')
        })
        current_time = end_time
    state['schedule'] = schedule
    return state

builder = StateGraph(StudentScheduleState)

builder.add_node("get_inputs", get_user_inputs)
builder.add_node("decide_order", decide_order)
builder.add_node("check_fit", check_time_fit)
builder.add_node("generate_schedule", generate_schedule)

builder.add_edge(START, "get_inputs")
builder.add_edge("get_inputs", "decide_order")
builder.add_edge("decide_order", "check_fit")
builder.add_edge("check_fit", "generate_schedule")
builder.add_edge("generate_schedule", END)

graph = builder.compile()

# For script, skip display
# from IPython.display import Image, display
# display(Image(graph.get_graph().draw_mermaid_png()))

result = graph.invoke({
    'math_hours': 0.0,
    'history_hours': 0.0,
    'coding_hours': 0.0,
    'total_hours': 0.0,
    'order': [],
    'fits': True,
    'suggestions': [],
    'schedule': []
})

print("Final State:")
print(result)

print("\nStudy Schedule:")
for item in result['schedule']:
    print(f"{item['task'].capitalize()}: {item['start']} - {item['end']}")
if result['suggestions']:
    print(f"\nSuggested to defer: {result['suggestions']}")
