
def extract_session_id(session_str:str):
    import re
    match = re.search(r"sessions/(.*)/contexts",session_str)
    if match:
        extracted_string = match.group(1)
        return extracted_string
    return ""

def get_str_from_food_dict(food_dict:dict):
    return ", ".join([f"{int(value)} {key}" for key,value in food_dict.items()])    

#if __name__=='__main__':
#   print( extract_session_id('projects/foodsie-9osc/agent/sessions/abc80ba4-29ee-1f0c-186b-88e11cee15ea/contexts/ongoing-order'))
#    print(get_str_from_food_dict({'samosa':2,'choole':5}))
