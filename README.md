#  Simple Agentic AI Task Planner

Build a Simple Agentic AI Task Planner using python that autonoumously plans a squence of tasks fora given goal. The goal is to prepare a simple "study schedule" for a student who need to complete three assignments(e.g., Math, Hitsory, and Coding) by the end of the day.


## How does the agent works - A brief Explanation 

The flow of the agent :- START -> get_inputs -> decide_orders_check_fit -> generate_schedule -> END .

The agent takes in the input from user , for which the logic is implemented in get_users function(nodes).
The get_inputs function takes asks the user for math, history and coding marks.
As soon as the user enter all three vaules, the entire pipeline in excecuted, starting with 

1. decide_order() function: in which first a list is created which fetch all user values for all three subjects. 
Then a sorted function is usedwhich sorts the tasks list based on the second element (at index 1) of each item within tasks, in ascending order by default.
All the values are iterated and the shortest value is returned(the miniumum schedule specified by user).

2. Further the edge connect to node check_time_fit() and , check is the condition is met, 
The condition is if the total values specified exceed 8 hours then , one of the subject which has minimum hours is returned as defer.

3. Finally the check_time_fit() connects to generate_schedule() node, and the defer subject is removed form the list and for reaming two the schedule is printed based on the current time.

4. For handling the invaild input like nagative time, the logic implemented is if the user_input < 0, then the error is raised saying , hours cannot be negative.

---

## Setup Instructions

### 2. Create and activate a virtual environment
```
conda create -p myvenv python=3.11
conda activate myenv
```
---

### 3. Install dependencies
```
pip install -r requirements.txt
```
---

### 4. Run the file
```
python main.py
```
---





