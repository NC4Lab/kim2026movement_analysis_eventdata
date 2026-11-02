import numpy as np
import math
import scipy.spatial.transform as tf

def relAngle(pos1, pos2):
    """
    Computes the angle from two 2D points (pos1 and pos2) relative to the x-axis. 

    Inputs: 
    - pos1, pos2: 2D coordinates as arrays

    Output:
    - A float representing the angle in radians (-π, π) where 0 is along the positive x-axis
    and positive angles are counter-clockwise

    """
    return math.atan2(pos2[1] - pos1[1], pos2[0] - pos1[0])

def rotToAngle(rot):
    """
    Converts a quaternion rotation to a yaw angle (rotation around vertical axis),
    then adjusts by subtracting π/2 to align with specified forward-facing reference.
    Assumes the desired heading reference is aligned with the positive y-axis.

    Inputs:
    - rot: Quaternion dictionary with keys 'x', 'y', 'z', 'w' (unit quaternion)

    Output:
    - A float representing the yaw angle (heading) in radians (-∞, ∞), minus π/2
    """
    return tf.Rotation.from_quat([rot['x'], rot['y'], rot['z'], rot['w']]).as_euler('xyz')[1] - math.pi/2

def angleDiff(angle1, angle2):
    """
    Computes the smallest absolute difference between two angles.
    
    Inputs:
    - angle1, angle2: angles in radians
    
    Output:
    - A float representing the absolute angular difference in radians [0, π]
    """
    return abs((angle1 - angle2 + math.pi) % (2*math.pi) - math.pi)

def circDiff(angle1, angle2):
    """
    Computes the signed minimal angular difference between two angles.
    
    Inputs:
    - angle1, angle2: angles in radians
    
    Output:
    - A float representing the signed angular difference in radians (-π, π)
    """
    return (angle2 - angle1 + math.pi) % (2 * math.pi) - math.pi

def wrap_to_pi(angles):
    """
    Wraps input angle(s) to the range [-π, π].
    
    Inputs:
    - angles: a float or numpy array of angles in radians
    
    Output:
    - Same as input, but all angles are wrapped to [-π, π] and returned as radians
    """
    return np.arctan2(np.sin(angles), np.cos(angles))

def wrap_to_2pi(angles):
    """
    Wraps input angle(s) to the range [0, 2π].
    
    Inputs:
    - angles: a float or numpy array of angles in radians
    
    Output:
    - Same as input, but all angles are wrapped to [0, 2π] and returned as radians
    """
    return angles % (2 * np.pi)