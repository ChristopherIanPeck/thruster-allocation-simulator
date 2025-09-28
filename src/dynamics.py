from dataclasses import dataclass 
import numpy as np 

@dataclass
class VesselParams:
    m: float = 200_000.0 # kg, surge (forward-back) mass 
    my: float = 200_000.0 # kg, surge (sideways) mass 
    Iz: float = 
