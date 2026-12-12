# Travel Weather Planner

For this lab, you will use conditional statements to determine whether commuting is possible based on the weather, the distance to travel, and the availability of a vehicle.

## Objective

Fulfill the user stories below and get all the tests to pass to complete the lab.

## User Stories

### Variables

Create the following variables:

- `distance_mi`: a number representing the distance to travel in miles.
- `is_raining`: a boolean representing whether the user is currently experiencing rainy weather.
- `has_bike`: a boolean representing whether the user has a bicycle.
- `has_car`: a boolean representing whether the user has a car.
- `has_ride_share_app`: a boolean representing whether the user has an app that allows them to request a ride.

### Conditional logic

- Use conditional statements to determine whether commuting is possible based on the values of these variables.
- Use `if`, `elif`, and `else` statements to evaluate the distance categories in ascending order.
- Use at least one boolean operator (`and`, `or`, or `not`) in your code.

### Commuting rules

- If `distance_mi` is a falsy value, print `False`.
- If the distance is less than or equal to 1 mile, print `True` only if it is not raining; otherwise, print `False`.
- If the distance is greater than 1 mile and less than or equal to 6 miles, print `True` only if the person has a bike and it is not raining; otherwise, print `False`.
- If the distance is greater than 6 miles, print `True` if the person has a car or has a ride-share app; otherwise, print `False`.
