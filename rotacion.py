import numpy as np


"""
NOTA ADICIONAL:
NUMPY USA RADIANES Y NO GRADOS, POR ESO SE CONVIERTEN LOS GRADOS A RADIANES EN CADA FUNCIÓN:
th = np.deg2rad(theta)
"""
def rot_x(x: float, y:float, z:float, theta:float):
    '''
    Descripcion
        Rota un punto en el espacio alrededor del eje X un ángulo dado en grados.

    Parameters:
        x (float): coordenada en el eje X del punto original.
        y (float): coordenada en el eje Y del punto original.
        z (float): coordenada en el eje Z del punto original.
        theta (float): ángulo de rotación en grados.

    Returns:
        numpy.ndarray: vector rotado como np.array([x', y', z']) en eje x.
    '''
    th = np.deg2rad(theta)
    c, s = np.cos(th), np.sin(th)

    """matriz de rotación para x como np.array"""
    R = np.array([[1, 0, 0],
                  [0, c, -s],
                  [0, s, c]], dtype=float)

    """Multiplicación de matrices (vector de coordenadas por matriz de rotación) para genear rotación"""
    p = np.array([x, y, z], dtype=float)
    return R @ p


def rot_y(x: float, y:float, z:float, theta:float):
    '''
    Descripcion
        Rota un punto en el espacio alrededor del eje Y un ángulo dado en grados.

    Parameters:
        x (float): coordenada en el eje X del punto original.
        y (float): coordenada en el eje Y del punto original.
        z (float): coordenada en el eje Z del punto original.
        theta (float): ángulo de rotación en grados.

    Returns:
        numpy.ndarray: vector rotado como np.array([x', y', z']) en eje y.
    '''
    th = np.deg2rad(theta)
    c, s = np.cos(th), np.sin(th)

    """matriz de rotación para y como np.array"""
    R = np.array([[c, 0, s],
                  [0, 1, 0],
                  [-s, 0, c]], dtype=float)

    """Multiplicación de matrices (vector de coordenadas por matriz de rotación) para genear rotación"""
    p = np.array([x, y, z], dtype=float)
    return R @ p


def rot_z(x: float, y:float, z:float, theta:float):
    '''
    Descripcion
        Rota un punto en el espacio alrededor del eje Z un ángulo dado en grados.

    Parameters:
        x (float): coordenada en el eje X del punto original.
        y (float): coordenada en el eje Y del punto original.
        z (float): coordenada en el eje Z del punto original.
        theta (float): ángulo de rotación en grados.

    Returns:
        numpy.ndarray: vector rotado como np.array([x', y', z']) en eje z.
    '''
    th = np.deg2rad(theta)
    c, s = np.cos(th), np.sin(th)

    """matriz de rotación para z como np.array"""
    R = np.array([[c, -s, 0],
                  [s, c, 0],
                  [0, 0, 1]], dtype=float)

    """Multiplicación de matrices (vector de coordenadas por matriz de rotación) para genear rotación"""
    p = np.array([x, y, z], dtype=float)
    return R @ p


def rotar(x: float, y:float, z:float, theta:float, axis):
    '''
    Descripcion
        Rota un punto en el espacio alrededor de un eje especificado ('x', 'y' o 'z')
        un ángulo dado en grados.

    Parameters:
        x (float): coordenada en el eje X del punto original.
        y (float): coordenada en el eje Y del punto original.
        z (float): coordenada en el eje Z del punto original.
        theta (float): ángulo de rotación en grados.
        axis (string): eje de rotación; puede tomar valor 'x', 'y' o 'z'.

    Returns:
        numpy.ndarray: vector rotado como np.array([x', y', z']).
    '''
    axis = axis.lower()
    if axis == 'x':
        return rot_x(x, y, z, theta)
    elif axis == 'y':
        return rot_y(x, y, z, theta)
    elif axis == 'z':
        return rot_z(x, y, z, theta)
    else:
        raise ValueError("El eje debe ser 'x', 'y' o 'z'.")


