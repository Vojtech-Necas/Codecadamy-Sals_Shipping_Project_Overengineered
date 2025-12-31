#Imports
from typing import List, Tuple
from enum import Enum
from dataclasses import dataclass
import sys

#Define type hints for rate tables
RateTable = List[Tuple[float, float]]

#Shipping Rate Tables
#Ground
GROUND_RATES: RateTable = [
    (2, 1.50),
    (6, 3.00),
    (10, 4.00),
    (None, 4.75)
]
FLAT_GROUND_FEE = 20.00

#Ground Premium
FLAT_GROUND_PREMIUM_FEE = 125.00

#Drone 
DRONE_RATES: RateTable = [
    (2, 4.50),
    (6, 9.00),
    (10, 12.00),
    (None, 14.25)
]

#Define Shipping Method Classes
class ShippingMethod(str, Enum):
    GROUND = 'Ground Shipping'
    GROUND_PREMIUM = 'Ground Shipping Premium'
    DRONE = 'Drone Shipping'

#Define named structure for best Shipping Option
@dataclass
class ShippingOption:
    method: ShippingMethod
    price: float

#Define Class for Shipping Logic
class Shipping:
    def __init__(self, weight: float):
        #Check for valid weight
        if weight <= 0:
            raise ValueError('Weight must be positive')
        self.weight = weight

    #Reusable helper function for cost calculation for all shipping methods
    def _calculate_cost(self, rates: RateTable, flat_fee: float = 0.0) -> float:
        for max_weight, price_per_lb in rates:
            if max_weight is None or self.weight <= max_weight:
                return self.weight * price_per_lb + flat_fee
        raise ValueError('No matching rate')

    #Ground Shipping cost calculation
    def ground_shipping_cost(self) -> float:
        return self._calculate_cost(GROUND_RATES, FLAT_GROUND_FEE)
            
    #Drone Shipping cost calculation        
    def drone_shipping_cost(self) -> float:
        return self._calculate_cost(DRONE_RATES)
            
    def best_price_for_shipping(self) -> ShippingOption:
        prices = {
            ShippingMethod.GROUND: self.ground_shipping_cost(),
            ShippingMethod.GROUND_PREMIUM: FLAT_GROUND_PREMIUM_FEE,
            ShippingMethod.DRONE: self.drone_shipping_cost()
        }

        best_method = min(prices, key=prices.get)
        return ShippingOption(best_method, prices[best_method])

#Test
try:
    user_shipping_weight = float(input('What is the weight of your shipment?\nWeight: '))
    user_shipment = Shipping(user_shipping_weight)
except ValueError:
    print('Please enter a valid - positive - weight.')
    sys.exit(1)

option = user_shipment.best_price_for_shipping()
print(f'The cheapest shipping method is {option.method.value} with a cost of ${option.price:.2f}.')