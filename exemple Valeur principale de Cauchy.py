import sympy as sp

# ---------------------------
# 1. Définition des symboles
# ---------------------------
x, t, eps = sp.symbols('x t eps', real=True, positive=True)
# x = point où l'on évalue (Kf)(x)
# t = variable d'intégration
# eps = petit paramètre > 0 pour "éviter" la singularité en t = x

# ---------------------------
# 2. Définition de l'intégrande
# ---------------------------
# On choisit f(t) = t et k(x,t) = 1
# Donc l'intégrande est : t / (x - t)
integrand = t / (x - t)

# ---------------------------
# 3. Découpage de l'intégrale
# ---------------------------
# On coupe l'intervalle [-1,1] en deux parties :
# - Gauche : [-1, x - eps]
# - Droite : [x + eps, 1]
# Cela permet de laisser un "trou" de largeur 2*eps autour de t = x
part_left  = sp.integrate(integrand, (t, -1, x - eps))
part_right = sp.integrate(integrand, (t, x + eps, 1))

# ---------------------------
# 4. Assemblage des deux parties
# ---------------------------
# On additionne les deux intégrales "trouées"
expr = part_left + part_right

# ---------------------------
# 5. Passage à la limite
# ---------------------------
# On fait tendre eps -> 0+ (par la droite)
# Cela correspond à la définition rigoureuse de la valeur principale de Cauchy
I = sp.limit(expr, eps, 0, dir='+')

# ---------------------------
# 6. Affichage du résultat
# ---------------------------
print("Expression finale de l'opérateur de Carleman :")
print(I)
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# Paramètres
x0 = 0.3   # position de la singularité
def integrand(t, x): return t / (x - t)

# Préparer la figure
fig, ax = plt.subplots(figsize=(8,5))
line_left, = ax.plot([], [], 'b')
line_right, = ax.plot([], [], 'g')

# Habillage
ax.axvline(x0, color='red', linestyle='--', label="Singularité t=x")
ax.axvline(-1, color='black', linestyle=':')
ax.axvline(1, color='black', linestyle=':')
ax.set_ylim(-10, 10)
ax.set_xlim(-1.2, 1.2)
ax.set_xlabel("t")
ax.set_ylabel("t / (x - t)")
ax.set_title("Animation : exclusion autour de la singularité")
ax.legend()
ax.grid(True)

# Fonction init
def init():
    line_left.set_data([], [])
    line_right.set_data([], [])
    return line_left, line_right

# Fonction update
def update(eps):
    t_left = np.linspace(-1, x0 - eps, 300)
    t_right = np.linspace(x0 + eps, 1, 300)
    y_left = integrand(t_left, x0)
    y_right = integrand(t_right, x0)

    # Mise à jour des lignes
    line_left.set_data(t_left, y_left)
    line_right.set_data(t_right, y_right)

    # Supprimer les anciens remplissages
    for coll in list(ax.collections):
        coll.remove()

    # Ajouter les nouvelles zones colorées
    ax.fill_between(t_left, y_left, alpha=0.2, color='blue')
    ax.fill_between(t_right, y_right, alpha=0.2, color='green')

    ax.set_title(f"Exclusion autour de la singularité (eps={eps:.3f})")
    return line_left, line_right

# Valeurs de eps qui diminuent
eps_values = np.linspace(0.3, 0.01, 40)

# Animation
ani = animation.FuncAnimation(fig, update, frames=eps_values,
                              init_func=init, blit=False, repeat=False)

# Sauvegarde GIF (marche toujours)
ani.save("carleman_pv_animation.gif", writer="pillow", fps=5)

# Sauvegarde MP4 (nécessite ffmpeg installé et accessible)
# ani.save("carleman_pv_animation.mp4", writer="ffmpeg", fps=5)

plt.show()
import numpy as np
import matplotlib.pyplot as plt

# Paramètres
x0 = 0.3   # position de la singularité
def integrand(t, x): return t / (x - t)

# Valeurs de eps qui diminuent
eps_values = np.linspace(0.3, 0.01, 40)

# Générer 40 images
for i, eps in enumerate(eps_values, start=1):
    fig, ax = plt.subplots(figsize=(6,4))

    # Parties gauche et droite
    t_left = np.linspace(-1, x0 - eps, 300)
    t_right = np.linspace(x0 + eps, 1, 300)
    y_left = integrand(t_left, x0)
    y_right = integrand(t_right, x0)

    # Tracé
    ax.plot(t_left, y_left, 'b', label="[-1, x-ε]")
    ax.plot(t_right, y_right, 'g', label="[x+ε, 1]")
    ax.fill_between(t_left, y_left, alpha=0.2, color='blue')
    ax.fill_between(t_right, y_right, alpha=0.2, color='green')
    ax.axvline(x0, color='red', linestyle='--', label="Singularité t=x")

    # Habillage
    ax.set_ylim(-10, 10)
    ax.set_xlim(-1.2, 1.2)
    ax.set_title(f"Exclusion autour de la singularité (eps={eps:.3f})")
    ax.legend()
    ax.grid(True)

    # Sauvegarde
    filename = f"frame_{i:02d}.png"
    plt.savefig(filename, dpi=120)
    plt.close(fig)

print("✅ 40 images générées (frame_01.png ... frame_40.png)")



