
# The data required for training and testing in the offline learning process, 
# and the data needed for unknown object parameter estimation.

def load_data(data_name):
    
    data_config = {
        

        # The data from 4500 to 54500 seconds is the data needed for SINDy learning, 
        # and the data from 50 to 70 seconds is the data for testing the identified unmodeled dynamics.
        "train": {  
            "path": "../data/data6_Fig.rev4/",            
            # "start_point": 547,
            "start_point": 1547,
            "end_point": 10548
        }        
    }

    if data_name not in data_config:
        print("error")
        return None

    data_info = data_config[data_name]
    path = data_info["path"]
    files = {
        "franka_ft": f"{path}Fext_local_forObjectEstimation.csv",
        "g": f"{path}robot_g_local.csv",
        "v": f"{path}object_velocity.csv",
        "a": f"{path}object_acceleration.csv"        
    }

    start_point = data_info["start_point"]
    end_point = data_info["end_point"]

    return start_point, end_point, *files.values()
