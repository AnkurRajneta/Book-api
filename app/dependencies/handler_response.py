
def create_response(message:str, status_code: int = 200, data = None):
    return{
        "data" : data,
        "message":message,
        "status_code": status_code,
        
        
    }