import os

import sys

from prompts import system_prompt

from google.genai import types

from dotenv import load_dotenv

from call_function import call_function

import argparse

load_dotenv()

from google import genai

from call_function import available_functions





api_key = os.environ.get("GEMINI_API_KEY")


client= genai.Client(api_key=api_key)


parser = argparse.ArgumentParser(description="Chatbot input")

parser.add_argument("user_prompt", type=str, help="Type")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]








for i in range(20):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt
        ),
    )

    if (response.usage_metadata is None):
        raise RuntimeError ("helpful message")


    promptTokens=response.usage_metadata.prompt_token_count
    responseTokens= response.usage_metadata.total_token_count

 
    if response.candidates:
        for candidate in response.candidates:
            messages.append(candidate.content)
    
    


    if response.function_calls == None:
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {promptTokens}")
            print(f"Response tokens: {responseTokens}")
            print(f"Response:\n {response.text}")
        else:
            print(f"Response:\n {response.text}")
        break

    else:
    

        functionResultsList=[]

        for function_call in response.function_calls:
            functionCallResult= call_function(function_call,args.verbose)
        
            if functionCallResult.parts is None:
                raise Exception ("parts empty")
            
            if functionCallResult.parts[0].function_response is None:
                raise Exception ("response empty")

            if functionCallResult.parts[0].function_response.response is None:
                raise Exception (".response empty")
            
            if args.verbose:
                print(f"-> {functionCallResult.parts[0].function_response.response}")
        
            functionResultsList.append(functionCallResult.parts[0])
        
        messages.append(types.Content(role="user", parts=functionResultsList))
else:       
    print("Max iterations reached without a final response")
    sys.exit(1)         



