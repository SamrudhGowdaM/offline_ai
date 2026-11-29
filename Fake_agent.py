from my_terminal import run_command


def fake_ai_brain(msg):
    last_msg = msg[-1]
    if "check my python version" in last_msg.lower():
        return "RUN: python --version"
    elif last_msg.lower() == "hi":
        return "Hey Hii!"
    elif last_msg.lower() == "hello":
        return "Hey Hello!"
    
    if "CMD_O/P: " in last_msg:
        return f"Done: Laptop is running {last_msg.replace("CMD_O/P: ","").strip()}"  
    return "Done: I don't know what to do!"
        
    
while True:
    conversation=[input("Enter the request: ")]
    if conversation[-1].lower()=="exit":
        
        break
    for i in range(2):
        ai_reply = fake_ai_brain(conversation)
        print("AI says ->", ai_reply)
        
        
        if ai_reply.startswith("RUN: "):
            cmd = ai_reply.replace("RUN: ","").strip()
            
            output = run_command(cmd)
            
            conversation.append(f"CMD_O/P: {output}")
            
        elif ai_reply.startswith("Done: "): 
            print("\nFinal Answer: ",ai_reply.replace("Done: ","").strip())
            break
       

    
    
    

    
    





































        
