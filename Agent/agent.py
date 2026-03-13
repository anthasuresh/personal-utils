#!/home/jet/venvs/generic/bin/python
import sys
from strands import Agent
from strands.models import OllamaModel
from agent_tools import get_tools_list 
from os import environ 

local_model = OllamaModel( 
                           #model_id="functiongemma", 
                           model_id="qwen3:4b-instruct", 
                           host="http://localhost:11434" )
"""
tools=get_tools_list(),
__system_prompt='''You are a File System Expert. Use your tools to explore the user's computer.
                DONOT answer any question other than file
                Politely say "I dont offer that service" '''
                

__system_prompt="You are a File System Expert." 
"""
__system_prompt='''You are a File System Expert. Use your tools to explore the user's computer.
                DONOT answer any question other than file'''

tools=get_tools_list(),

file_agent = Agent( model=local_model,
                    tools=tools,
                    system_prompt=__system_prompt
)

if __name__ == "__main__":
    prompt=sys.argv[1] 
    environ['__LOGGABLE__']='True'

    print(f"--- Ask: {prompt}\n")
    response = file_agent(prompt)
    print('\n\n')
