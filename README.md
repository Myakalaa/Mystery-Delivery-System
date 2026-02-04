# Mystery Delivery System – FastBox

# Overview 
This project simulates a one-day delivery operation for a fictional company FastBox.
Packages are assigned to the nearest delivery agent based on Euclidean distance and delivery statistics are generated

# Assumptions
1. Nearest agent is determined using euclidean distance from agent to warehouse.
2. If two agents are equidistant, the agent with smaller ID is selected.
3. Packages are processed in the given input order.
4. Efficiency is calculated as average distance per delivery
5. Input JSON may use either dictionary-based or list-based structure; both
are supported.

# How to Run
python main.py