import n_body_functions as funcy
import numpy as np
import matplotlib.pyplot as plt

# define constants and steps etc.
number_of_steps = 100 #s
solar_mass = 1.989e30 #kg, solar mass
earth_dist = 1.496e11 #m, 1 AU
earth_velocity = 29780 #m/s, earth average velocity
total_time = 15552000
time_step = total_time/number_of_steps

# Set initial values
Earth_x_vel_init = 0
Earth_y_vel_init = earth_velocity
Earth_x_coord_init = earth_dist
Earth_y_coord_init = 0
time = 0
Earth_x_loc = []
Earth_y_loc = []
count = 0

while time <= total_time:
    if time == 0:
        Earth_x_loc.append(Earth_x_coord_init)
        Earth_y_loc.append(Earth_y_coord_init)

        new_x_loc = Earth_x_coord_init
        new_y_loc = Earth_y_coord_init
        new_x_vel = Earth_x_vel_init
        new_y_vel = Earth_y_vel_init

        time += time_step
        count+=1
        print('Loop start')
    else:
        new_x_loc, new_y_loc, new_x_vel, new_y_vel = funcy.calc_dist_vel_in_step(new_x_loc, new_y_loc, solar_mass, time_step, new_x_vel, new_y_vel)

        Earth_x_loc.append(new_x_loc)
        Earth_y_loc.append(new_y_loc)
        time += time_step
        count+=1

    if count%10  == 0:
        print(count)

    

Earth_x_loc = np.array(Earth_x_loc)
Earth_y_loc = np.array(Earth_y_loc)

plt.scatter(Earth_x_loc, Earth_y_loc)
plt.show