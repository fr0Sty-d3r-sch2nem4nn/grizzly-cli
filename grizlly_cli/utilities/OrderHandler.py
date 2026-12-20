order_action_codes:dict[int, str]={
    -1:'Canceled Activation',
    1:'Number Ready to use',
    3:'Request Next Code',
    6: 'Complete Activation',
    8: 'Canceled Activation'
}

order_status_messages:dict[str, str]={
    "ACCESS_READY": "Number is ready to be used !",
    "ACCESS_RETRY_GET": 'Retry to get another verification code !',
    "ACCESS_ACTIVATION": "Activation completed !",
    "ACCESS_CANCEL": "Access Canceled !"
}


def is_valid_order_action(param:int)->bool:
    if order_action_codes.get(param):
        return True
    
    return False