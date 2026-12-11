# Cuentas de demostración

Todas las cuentas de los datos de prueba (`escuela/fixtures/01_usuarios.json`) usan la misma contraseña:

**Contraseña:** `PortalDemo2026`

Son datos ficticios para la demo. No uses esta contraseña en un colegio real.

| Rol | Usuarios |
|---|---|
| Administrador | `perro.thisisfine` |
| Docentes | `harold.dolor`, `gato.grumpy`, `chad.gigachad`, `meme.stonks`, `shrek.ogro` |
| Alumnos | `doge.shiba`, `cheems.bonk`, `pepe.rana`, `wojak.feels`, `nyan.cat`, `troll.face`, `big.chungus`, `brian.badluck`, `success.kid`, `karen.gerente`, `rick.roll`, `ugandan.knuckles` |

La cuenta `martyn` (superusuario) no es parte de los datos de prueba y mantiene su propia contraseña.

## Ojo

Estas cuentas entran por `/login/`. Lo que cada una puede ver y hacer depende de su grupo (Administradores, Docentes, Alumnos), así que primero ejecuta `python manage.py crear_grupos`. Sin grupo, la cuenta entra pero no ve ninguna sección.

Ninguna de estas cuentas tiene `is_staff`, así que **no pueden entrar al panel `/admin/`**. Para entrar al admin usa `martyn`.

Si vuelves a cargar los fixtures, las contraseñas se mantienen, porque el hash ya está guardado en `01_usuarios.json`.
