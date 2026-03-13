#!/home/jet/venvs/generic/bin/python
import sys
from strands import Agent
from strands.models import OllamaModel
from os import environ 
from strands_tools import cron, calculator, shell, diagram

local_model = OllamaModel( 
                           model_id="llama3.1:8b-instruct-q2_K", 
                           host="http://localhost:11434" )

__system_prompt='''You are a File System Expert. Use your tools to explore the user's computer.
                DONOT answer any question other than file'''

tools=(cron,calculator, shell,diagram)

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
