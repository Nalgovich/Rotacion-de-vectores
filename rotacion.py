import numpy as np

def rot_x(x, y, z, theta):
    '''
    Rota un vector (x, y, z) respecto al eje X.

    Parameters:
        x (float): coordenada en X
        y (float): coordenada en Y
        z (float): coordenada en Z
        theta (float): ángulo de rotación en radianes

    Returns:
        np.ndarray: vector rotado [x', y', z']
    '''
    R = np.array([
        [1, 0, 0],
        [0, np.cos(theta), -np.sin(theta)],
        [0, np.sin(theta),  np.cos(theta)]
    ])
    v = np.array([x, y, z])
    return R @ v

def rot_y(x, y, z, theta):
    '''
    Rota un vector (x, y, z) respecto al eje Y.

    Parameters:
        x (float): coordenada en X
        y (float): coordenada en Y
        z (float): coordenada en Z
        theta (float): ángulo de rotación en radianes

    Returns:
        np.ndarray: vector rotado [x', y', z']
    '''
    R = np.array([
        [ np.cos(theta), 0, np.sin(theta)],
        [0, 1, 0],
        [-np.sin(theta), 0, np.cos(theta)]
    ])
    v = np.array([x, y, z])
    return R @ v

def rot_z(x, y, z, theta):
    '''
    Rota un vector (x, y, z) respecto al eje Z.

    Parameters:
        x (float): coordenada en X
        y (float): coordenada en Y
        z (float): coordenada en Z
        theta (float): ángulo de rotación en radianes

    Returns:
        np.ndarray: vector rotado [x', y', z']
    '''
    R = np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta),  np.cos(theta), 0],
        [0, 0, 1]
    ])
    v = np.array([x, y, z])
    return R @ v


def rotar(x, y, z, theta, axis):
    '''
    Rota un vector (x, y, z) respecto al eje especificado.

    Parameters:
        x (float): coordenada en X
        y (float): coordenada en Y
        z (float): coordenada en Z
        theta (float): ángulo de rotación en radianes
        axis (string): eje de rotacion; puede ser 'x', 'y' o 'z'.

    Returns:
        np.ndarray: vector rotado [x', y', z']
    '''
    if axis.lower() == 'x':
        return rot_x(x, y, z, theta)
    elif axis.lower() == 'y':
        return rot_y(x, y, z, theta)
    elif axis.lower() == 'z':
        return rot_z(x, y, z, theta)
    else:
        raise ValueError("El eje debe ser 'x', 'y' o 'z'.")
