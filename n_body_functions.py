import math

# Define constants
G = -6.6743e-11 #m^3 kg^-1 s^-2 Newton's gravitational constant

def calc_distance(x_loc, y_loc):
    distance = math.sqrt(x_loc**2 + y_loc**2)
    return distance

def calc_xy_components(x_info, y_info, length):
    if x_info > 0 and y_info == 0:
        theta = 0
    elif x_info == 0 and y_info > 0:
        theta = math.pi/2
    elif x_info < 0 and y_info == 0:
        theta = math.pi
    elif x_info == 0 and y_info <0:
        theta = 3*math.pi/2
    else:
        theta = math.atan(y_info/x_info)
        
    x_comp = length*math.cos(theta)
    y_comp = length*math.sin(theta)
    return x_comp, y_comp

def calc_acceleration (mass, dist):
    acceleration = (G*mass)/dist**2
    return acceleration

def calc_dist_vel_in_step(body_x_coord, body_y_coord, mass, time_step, body_x_vel, body_y_vel):
    body_dist = calc_distance(body_x_coord, body_y_coord)
    body_accelleration = calc_acceleration(mass, body_dist)
    body_x_accel, body_y_accel = calc_xy_components(body_x_coord, body_y_coord, body_accelleration)
    body_x_vel_new = body_x_accel * time_step
    body_y_vel_new = body_y_accel * time_step
    body_x_coord_new = body_x_vel * time_step
    body_y_coord_new = body_y_vel * time_step

    return body_x_coord_new, body_y_coord_new, body_x_vel_new, body_y_vel_new