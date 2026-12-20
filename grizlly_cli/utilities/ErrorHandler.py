error_cases = {
    "NO_KEY":"No key has been provided.",
    "BAD_KEY": "Bad key has been provided", 
    "NO_BALANCE": "Your account has not been set up and does not have a balance.", 
    "NO_NUMBERS": "You have no numbers", 
    "The service is prohibited for sale by administration":"The service is prohibited for sale by administration", 
    "SERVICE_UNAVAILABLE_REGION":"Service is not available for your region.",
    "ERROR_SQL":"Something went wrong with the SQL enquiry.",
    "NO_ACTIVATION":"No activations are available.",
    "BAD_SERVICE": "Bad service has been provided.",
    "BAD_STATUS":"Bad status has been returned.",
    "BAD_ACTION":"Bad action has been provided",
    "EARLY_CANCEL_DENIED": "Denied to cancel the order before 1.5 minute elapsed." 
    }

def is_error_detected(error:str):
    return error_cases.get(error) is not None


def retrieve_error_message(error:str) -> str:
    return (error_cases[error])