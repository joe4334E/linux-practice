# Bandit desde 0

Guía completa de los 34 niveles (bandit0 → bandit33) del wargame [Bandit](https://overthewire.org/wargames/bandit/) de OverTheWire.

**Datos de conexión:**
- servidor: `bandit.labs.overthewire.org`
- puerto: `2220`
- usuario: `bandit0` … `bandit33`

**Consejo:** crea un archivo de notas local y guarda cada contraseña que vayas obteniendo. Las contraseñas no se guardan automáticamente y, si no las anotas, tendrás que empezar desde bandit0.

---

## BANDIT LEVEL 0

Debes conectarte por SSH al servidor.

```bash
ssh bandit0@bandit.labs.overthewire.org -p 2220
```

La contraseña inicial es `bandit0`. Una vez dentro, continúa con el nivel 0→1.

---

## BANDIT LEVEL 0→1

**Objetivo:** la contraseña del nivel 1 está en un archivo llamado `readme` en el home.

**Concepto nuevo:** `ls` lista archivos y `cat` muestra el contenido de un archivo.

```bash
ls          # ves el archivo readme
cat readme  # muestra la contraseña de bandit1
```

**Verificación:** copia la contraseña y entra como bandit1:

```bash
ssh bandit1@bandit.labs.overthewire.org -p 2220
```

---

## BANDIT LEVEL 1→2

**Objetivo:** la contraseña está en un archivo llamado `-` en el home.

**Concepto nuevo: *dashed filenames***. Un archivo cuyo nombre empieza con `-` se interpreta como una opción/flag. `cat -` no lee el archivo, espera entrada del teclado.

**Solución:** usa `./` para indicar que es una ruta (no un flag):

```bash
ls          # verás el archivo "-"
cat ./-     # así se lee correctamente
# alternativa: cat < -
```

**Verificación:** entra como bandit2 con la contraseña mostrada.

---

## BANDIT LEVEL 2→3

**Objetivo:** la contraseña está en un archivo llamado `--spaces in this filename--`.

**Concepto nuevo:** nombres de archivo con espacios. Debes escaparlos o entrecomillarlos para que el shell lo trate como un solo argumento.

```bash
ls
cat "--spaces in this filename--"   # entre comillas
# o escapando cada espacio con barra invertida:
cat spaces\ in\ this\ filename
```

En caso de que no funcione tomalo como si fuese una ruta:


```bash
cat ../--spaces\ in\ this\ filename--
```

**Verificación:** entra como bandit3 con la contraseña mostrada.

---

## BANDIT LEVEL 3→4

**Objetivo:** la contraseña está en un archivo `oculto` dentro del directorio `inhere`.

**Concepto nuevo:** los archivos ocultos empiezan con `.` y `ls -a` los muestra.

```bash
cd inhere
ls -a       # -a muestra los archivos ocultos (archivo .hidden)
cat .hidden
```

**Verificación:** entra como bandit4 con la contraseña mostrada.

---

## BANDIT LEVEL 4→5

**Objetivo:** la contraseña está en el único archivo *legible para humanos* del directorio `inhere`.

**Concepto nuevo:** el comando `file` detecta el tipo de un archivo (texto, binario, etc.).

```bash
cd inhere
file ./-file*    # uno de ellos dirá "ASCII text", los demás "data" o binarios
cat ./-file07    # lee el que sea ASCII text
```

**Verificación:** entra como bandit5 con la contraseña mostrada.

---

## BANDIT LEVEL 5→6

**Objetivo:** la contraseña está en un archivo dentro de `inhere` con estas propiedades:
- legible para humanos
- 1033 bytes de tamaño
- no ejecutable

**Concepto nuevo:** el comando `find` para buscar archivos por atributos.

```bash
cd inhere
find . -type f -size 1033c ! -executable
# (1033c = 1033 bytes; ! -executable = que NO sea ejecutable)
cat ./maybehere07/.file2   # o la ruta que te muestre find
```

**Verificación:** entra como bandit6 con la contraseña mostrada.

---

## BANDIT LEVEL 6→7

**Objetivo:** la contraseña está en **algún lugar del servidor**, con estas propiedades:
- owner (dueño): user `bandit7`
- group: `bandit6`
- 33 bytes de tamaño

**Concepto nuevo:** `find` buscando por todo el sistema de archivos. Redirige los errores a `/dev/null` para no ver mensajes de "Permission denied".

```bash
find / -user bandit7 -group bandit6 -size 33c 2>/dev/null
# resultado: /var/lib/dpkg/info/bandit7.password
cat /var/lib/dpkg/info/bandit7.password
```

**Verificación:** entra como bandit7 con la contraseña mostrada.

---

## BANDIT LEVEL 7→8

**Objetivo:** la contraseña está en `data.txt`, junto a la palabra `millionth`.

**Concepto nuevo:** `grep` filtra líneas que contienen un texto.

```bash
grep millionth data.txt
```

**Verificación:** entra como bandit8 con la contraseña mostrada.

---

## BANDIT LEVEL 8→9

**Objetivo:** en `data.txt` la contraseña es la **única línea que aparece una sola vez** (las demás se repiten).

**Concepto nuevo:** pipelines (`|`), `sort` y `uniq`.

```bash
sort data.txt | uniq -u
# sort ordena las líneas (necesario para que uniq detecte duplicados)
# uniq -u muestra solo las líneas únicas
```

**Verificación:** entra como bandit9 con la contraseña mostrada.

---

## BANDIT LEVEL 9→10

**Objetivo:** la contraseña está en `data.txt` como una de las pocas cadenas legibles, precedida por varios `=`.

**Concepto nuevo:** `strings` extrae las cadenas de texto legibles de un archivo binario.

```bash
strings data.txt | grep '='
```

**Verificación:** entra como bandit10 con la contraseña mostrada.

---

## BANDIT LEVEL 10→11

**Objetivo:** `data.txt` contiene datos codificados en **base64**.

**Concepto nuevo:** `base64 -d` decodifica.

```bash
base64 -d data.txt
```

**Verificación:** entra como bandit11 con la contraseña mostrada.

---

## BANDIT LEVEL 11→12

**Objetivo:** `data.txt` tiene todas las letras rotadas 13 posiciones (cifrado **ROT13**).

**Concepto nuevo:** `tr` traduce/convierte caracteres. ROT13 rota A↔N, B↔O, etc.

```bash
cat data.txt | tr 'A-Za-z' 'N-ZA-Mn-za-m'
# La fórmula "N-ZA-M" es la tabla ROT13 completa
```

**Verificación:** entra como bandit12 con la contraseña mostrada.

---

## BANDIT LEVEL 12→13

**Objetivo:** `data.txt` es un **hexdump** de un archivo que fue comprimido muchas veces seguidas.

**Concepto nuevo:** `xxd -r` revierte un hexdump, y se debe descomprimir en cadena (gzip, bzip2, tar) hasta llegar a un archivo de texto. Trabaja en `/tmp` con un nombre difícil de adivinar.

```bash
mkdir /tmp/bandit12 && cd /tmp/bandit12
cp ~/data.txt .
xxd -r data.txt > data     # revierte el hexdump
file data                  # te dice el tipo: gzip, bzip2, tar, etc.

# Repite este patrón (mv a extensión correcta y descomprime) hasta que file diga "ASCII text":
file data
mv data data.gz && gunzip data.gz        # si dice gzip
file data
mv data data.bz2 && bzip2 -d data.bz2    # si dice bzip2
file data
mv data data.tar && tar xf data.tar      # si dice tar (suelta archivos data5.bin, data6.bin...)
file data6.bin
# ... sigue con mv/descompresión según lo que diga file ...

file data8        # cuando diga "ASCII text" ya está
cat data8
```

**Verificación:** entra como bandit13 con la contraseña mostrada.

---

## BANDIT LEVEL 13→14

**Objetivo:** esta vez no te dan una contraseña, sino una **clave SSH privada** (`sshkey.private`) para entrar a bandit14. La contraseña de bandit14 está en `/etc/bandit_pass/bandit14` (solo legible por bandit14).

**Concepto nuevo:** uso de claves SSH. La clave necesita permisos `600` (no puede ser accesible por otros usuarios).

```bash
chmod 600 sshkey.private
ssh -i sshkey.private bandit14@localhost -p 2220
# ¡No pide contraseña! Usa la clave.
cat /etc/bandit_pass/bandit14   # contraseña de bandit14
```

**Verificación:** anota la contraseña (la usarás en el nivel 14→15). Sal y entra como bandit14 normalmente:

```bash
exit
ssh bandit14@bandit.labs.overthewire.org -p 2220
```

---

## BANDIT LEVEL 14→15

**Objetivo:** hay que enviar la contraseña de bandit14 al **puerto 30000 de localhost**.

**Concepto nuevo:** `nc` (netcat) conecta con un puerto TCP. Se conecta, escribes la contraseña y el servidor responde con la contraseña del siguiente nivel.

```bash
nc localhost 30000
# escribe la contraseña de bandit14 y presiona Enter
```

**Verificación:** el servidor responde con la contraseña de bandit15. Entra como bandit15.

---

## BANDIT LEVEL 15→16

**Objetivo:** enviar la contraseña de bandit15 al **puerto 30001** de localhost, pero esta vez cifrado con **SSL/TLS**.

**Concepto nuevo:** `openssl s_client` abre una conexión cifrada SSL/TLS. Si ves "DONE", "RENEGOTIATING" o "KEYUPDATE", relee la sección "CONNECTED COMMANDS" del manpage (la opción `-ign_eof` o `-quiet` lo soluciona).

```bash
openssl s_client -connect localhost:30001 -ign_eof
# escribe la contraseña de bandit15 y presiona Enter
```

**Verificación:** responde con la contraseña de bandit16. Entra como bandit16.

---

## BANDIT LEVEL 16→17

**Objetivo:** enviar la contraseña de bandit16 a **un puerto de localhost entre 31000 y 32000**. Primero hay que escanear cuáles están abiertos y cuáles hablan SSL/TLS. Solo 1 devuelve las credenciales; los demás devuelven lo que envíes.

**Concepto nuevo:** `nmap` para escanear puertos; `openssl s_client` para probar SSL.

```bash
nmap -p 31000-32000 localhost
# Salida: algunos puertos OPEN, normalmente el que termina en ...790 habla SSL

# Conéctate por SSL a cada puerto abierto:
openssl s_client -connect localhost:31790 -quiet
# escribe la contraseña de bandit16 y presiona Enter
```

**Resultado:** te devuelve una **clave RSA privada**. Cópiala, pégala en un archivo local y úsala para entrar a bandit17:

```bash
# en tu máquina local, guarda la clave como /tmp/key17
chmod 600 /tmp/key17
ssh -i /tmp/key17 bandit17@bandit.labs.overthewire.org -p 2220
cat /etc/bandit_pass/bandit17
```

**Verificación:** anota la contraseña de bandit17 y entra normalmente a bandit17.

---

## BANDIT LEVEL 17→18

**Objetivo:** en el home hay dos archivos: `passwords.old` y `passwords.new`. La contraseña de bandit18 es la **única línea que cambió** entre ellos (está en `passwords.new`).

**Concepto nuevo:** `diff` compara dos archivos línea a línea.

```bash
diff passwords.new passwords.old
# La línea que aparece con "<" es la nueva (passwords.new) = contraseña de bandit18
```

**Verificación:** entra como bandit18. Ojo: verás "Byebye!" al entrar... eso es el siguiente nivel.

---

## BANDIT LEVEL 18→19

**Objetivo:** la contraseña está en un archivo `readme` del home, pero el `.bashrc` está modificado para que **cierre la sesión** al entrar por SSH.

**Concepto nuevo:** ejecutar un comando remoto directamente sin que se cargue el shell interactivo:

```bash
ssh bandit18@bandit.labs.overthewire.org -p 2220 "cat readme"
# Ejecuta el comando y sale antes de que .bashrc te expulse
# Alternativa si no funciona: ssh ... -t /bin/sh
```

**Verificación:** obtienes la contraseña de bandit19. Anótala y sigue.

---

## BANDIT LEVEL 19→20

**Objetivo:** hay un binario **setuid** en el home. Ejecútalo sin argumentos para ver cómo usarlo. Gracias a setuid corre con permisos de bandit20.

**Concepto nuevo:** `setuid` (`s` en los permisos) permite que un binario se ejecute como su dueño, no como el usuario actual. Así, `bandit20-do` puede leer archivos de bandit20.

```bash
ls -l               # verás -rwsr-x--- ... bandit20-do
./bandit20-do       # te dice: "Run a command as another user."
./bandit20-do cat /etc/bandit_pass/bandit20
```

**Verificación:** obtienes la contraseña de bandit20. Entra como bandit20.

---

## BANDIT LEVEL 20→21

**Objetivo:** el binario `suconnect` se conecta al puerto que le pases como argumento, lee una línea y la compara con la contraseña de bandit20. Si es correcta, devuelve la contraseña de bandit21.

**Concepto nuevo:** levantar un "daemon" propio con `nc` en segundo plano y el control de trabajos de la shell (`&`, `jobs`, `fg`, `bg`).

```bash
echo "<contraseña_de_bandit20>" | nc -l -p 1234 &
# Levanta un servidor en el puerto 1234 que sirve la contraseña de bandit20
./suconnect 1234
# suconnect se conecta al puerto, lee la contraseña y devuelve la de bandit21
```

**Verificación:** obtienes la contraseña de bandit21. Entra como bandit21.

---

## BANDIT LEVEL 21→22

**Objetivo:** un programa se ejecuta automáticamente cada cierto tiempo con **cron**. Hay que mirar la configuración en `/etc/cron.d/`.

**Concepto nuevo:** cron es el planificador de tareas de Linux. Los scripts de tareas pueden leerse para entender qué hacen.

```bash
ls -la /etc/cron.d/                    # ves cronjob_bandit22, etc.
cat /etc/cron.d/cronjob_bandit22       # ejecuta /usr/bin/cronjob_bandit22.sh
cat /usr/bin/cronjob_bandit22.sh       # copia la pass de bandit22 a /tmp/<archivo>
cat /tmp/<archivo_indicado_en_el_script>
```

**Verificación:** obtienes la contraseña de bandit22. Entra como bandit22.

---

## BANDIT LEVEL 22→23

**Objetivo:** otro cron. El script genera el nombre del archivo destino con un hash.

**Concepto nuevo:** leer scripts ajenos y reproducir su lógica (pipe de `md5sum | cut`).

```bash
cat /etc/cron.d/cronjob_bandit23
cat /usr/bin/cronjob_bandit23.sh
# el script calcula: echo "I am user $myname" | md5sum | cut -d ' ' -f 1
# y copia la pass de bandit23 a /tmp/<ese_hash>

# Tú puedes calcular el archivo destino para bandit23:
echo "I am user bandit23" | md5sum | cut -d ' ' -f 1
cat /tmp/<hash_resultante>
```

**Verificación:** obtienes la contraseña de bandit23. Entra como bandit23.

---

## BANDIT LEVEL 23→24

**Objetivo:** otro cron ejecuta **todos los scripts** que haya en `/var/spool/bandit24` (writable para bandit23). El script se ejecuta con permisos de bandit24. Debes crear tu primer script que copie la contraseña a un lugar que puedas leer.

**Concepto nuevo:** escribir y dar permisos de ejecución a un script (`chmod +x`). Cuidado: el script se elimina tras ejecutarse, guarda una copia.

```bash
mkdir -p /tmp/bandit24
cat > /tmp/bandit24/script.sh << 'EOF'
#!/bin/bash
cat /etc/bandit_pass/bandit24 > /tmp/bandit24/password
chmod 666 /tmp/bandit24/password
EOF
chmod +x /tmp/bandit24/script.sh

cp /tmp/bandit24/script.sh /var/spool/bandit24/
sleep 60                      # espera a que cron lo ejecute
cat /tmp/bandit24/password    # contraseña de bandit24
```

**Verificación:** obtienes la contraseña de bandit24. Entra como bandit24.

---

## BANDIT LEVEL 24→25

**Objetivo:** un daemon escucha en el **puerto 30002**. Si le mandas la contraseña de bandit24 más un **PIN de 4 dígitos** correcto, devuelve la contraseña de bandit25. Hay que probar las 10 000 combinaciones (brute-force). No necesitas crear una conexión nueva por cada intento.

**Concepto nuevo:** brute-force con un bucle y redirección de entrada a `nc`.

```bash
for i in $(seq -w 0 9999); do
  echo "<contraseña_de_bandit24> $i"
done > /tmp/pins.txt

cat /tmp/pins.txt | nc localhost 30002
# o: nc localhost 30002 < /tmp/pins.txt
# Busca en la salida la línea que diga "Correct!"
```

**Verificación:** la línea "Correct!" contiene la contraseña de bandit25. Entra como bandit25.

---

## BANDIT LEVEL 25→26

**Objetivo:** en el home hay una clave SSH para bandit26. Pero el **shell** de bandit26 no es bash: es otra cosa (un script que usa `more`). Hay que averiguar qué es y cómo escapar de él.

**Concepto nuevo:** cuando el shell de un usuario es un programa interactivo como `more` (paginador), se puede explotar para ejecutar comandos (press `v` abre vim dentro de `more`).

```bash
chmod 600 bandit26.sshkey
ssh -i bandit26.sshkey bandit26@localhost -p 2220
# Se abre "more" mostrando un texto y sale casi de inmediato.
# Truco: encoge mucho tu ventana de terminal para que more no quepa
# y se quede en modo interactivo ("--More--").

# En more, presiona la tecla "v" → se abre vim
# En vim escribe:
:e /etc/bandit_pass/bandit26
# Lee la contraseña y sal con :q!
```

**Verificación:** obtienes la contraseña de bandit26.

---

## BANDIT LEVEL 26→27

**Objetivo:** ahora entras como bandit26 con la contraseña, pero vuelve a aparecer el paginador `more` que es su shell. Hay que escapar para obtener una shell y leer la contraseña de bandit27.

**Concepto nuevo:** dentro de vim se puede lanzar una shell real con `:shell`.

```bash
ssh bandit26@bandit.labs.overthewire.org -p 2220
# Encoge la ventana de la terminal para que more se quede en "—More—"
# presiona "v" para abrir vim, y dentro de vim:
:set shell=/bin/bash
:shell
# Ahora tienes una shell real como bandit26
cat /etc/bandit_pass/bandit27
```

**Verificación:** obtienes la contraseña de bandit27. Entra como bandit27.

---

## BANDIT LEVEL 27→28

**Objetivo:** hay un repositorio git en `ssh://bandit27-git@localhost:2220/home/bandit27-git/repo`. La contraseña de `bandit27-git` es la misma que la de `bandit27`. Clónalo y encuentra la contraseña.

**Concepto nuevo:** `git clone` para copiar un repositorio remoto.

```bash
mkdir -p /tmp/git27 && cd /tmp/git27
git clone ssh://bandit27-git@localhost:2220/home/bandit27-git/repo
# te pide la contraseña de bandit27
cd repo
ls && cat README     # la contraseña de bandit28 está en el README
```

**Verificación:** obtienes la contraseña de bandit28. Entra como bandit28.

---

## BANDIT LEVEL 28→29

**Objetivo:** mismo esquema de git, pero ahora el README en la versión actual no contiene la contraseña real... había una en un commit anterior.

**Concepto nuevo:** el historial de git: `git log` muestra commits; `git show` revela los cambios de un commit.

```bash
mkdir -p /tmp/git28 && cd /tmp/git28
git clone ssh://bandit28-git@localhost:2220/home/bandit28-git/repo
cd repo
cat README.md                    # la contraseña está censurada/borrada
git log --oneline                # hay varios commits
git show <hash_del_commit_anterior>
# o simplemente: git log -p   (muestra todos los cambios del historial)
```

**Verificación:** el commit anterior contiene la contraseña real de bandit29. Entra como bandit29.

---

## BANDIT LEVEL 29→30

**Objetivo:** el repo de bandit29-git oculta la contraseña en una **rama** distinta.

**Concepto nuevo:** ramas de git: `git branch -a` lista todas las ramas (incluidas las remotas).

```bash
mkdir -p /tmp/git29 && cd /tmp/git29
git clone ssh://bandit29-git@localhost:2220/home/bandit29-git/repo
cd repo
cat README.md
git branch -a                    # verás una rama "dev" o similar
git show origin/dev:README.md    # lee el README de esa rama
# o: git checkout dev  y luego cat README.md
```

**Verificación:** obtienes la contraseña de bandit30. Entra como bandit30.

---

## BANDIT LEVEL 30→31

**Objetivo:** el repo de bandit30-git oculta la contraseña en una **etiqueta (tag)**.

**Concepto nuevo:** tags de git: `git tag` las lista y `git show` muestra su contenido.

```bash
mkdir -p /tmp/git30 && cd /tmp/git30
git clone ssh://bandit30-git@localhost:2220/home/bandit30-git/repo
cd repo
cat README.md        # "no password here, it's in a tag"
git tag              # verás una etiqueta (p.ej. "secret")
git show secret      # muestra el contenido de la etiqueta (la contraseña)
```

**Verificación:** obtienes la contraseña de bandit31. Entra como bandit31.

---

## BANDIT LEVEL 31→32

**Objetivo:** el repo de bandit31-git te pide que **subas (push)** un archivo al repositorio remoto.

**Concepto nuevo:** `git add`, `git commit`, `git push`. El `.gitignore` ignora los `*.txt`, así que hay que forzar la adición con `-f`.

```bash
mkdir -p /tmp/git31 && cd /tmp/git31
git clone ssh://bandit31-git@localhost:2220/home/bandit31-git/repo
cd repo
cat README.md        # instrucciones: crear key.txt con la contraseña de bandit31
ls -la               # verás un .gitignore que ignora *.txt
echo "<contraseña_de_bandit31>" > key.txt

git add -f key.txt
git commit -m "key"
git push origin master
# El servidor responde con la contraseña de bandit32
```

**Verificación:** obtienes la contraseña de bandit32. Entra como bandit32.

---

## BANDIT LEVEL 32→33

**Objetivo:** al entrar, te recibe un **UPPERCASE SHELL**: todo lo que escribes se convierte a mayúsculas y falla (`LS`, `CAT`... no existen).

**Concepto nuevo:** variable especial `$0` → el nombre de la shell actual. Las mayúsculas no afectan a `$`, así que `$0` te abre una shell normal.

```bash
ssh bandit32@bandit.labs.overthewire.org -p 2220
# te recibe: "WELCOME TO THE UPPERCASE SHELL"

$0
# ahora tienes una shell normal (sh)
ls
cat /etc/bandit_pass/bandit33
```

**Verificación:** obtienes la contraseña de bandit33. ¡Último nivel!

---

## BANDIT LEVEL 33→FIN

**Objetivo:** conectarte a bandit33 y leer el archivo final.

```bash
ssh bandit33@bandit.labs.overthewire.org -p 2220
ls            # verás README.txt
cat README.txt
```

**Resultado:** un mensaje de felicitación del equipo de OverTheWire. Has completado los 34 niveles de Bandit.

---

## Resumen de comandos clave

| Herramienta | Uso |
|---|---|
| `ssh user@host -p 2220` | conectar al juego |
| `cat`, `ls`, `ls -a`, `cd` | explorar archivos |
| `file` | saber el tipo de un archivo |
| `find` | buscar por nombre, tamaño, permisos, dueño |
| `grep` | filtrar contenido |
| `sort \| uniq -u` | encontrar línea única |
| `strings` | extraer texto legible de binarios |
| `base64 -d` | decodificar base64 |
| `tr` | traducir caracteres (ROT13) |
| `xxd -r` | revertir hexdump |
| `nc` | conexiones TCP a puertos |
| `openssl s_client` | conexiones SSL/TLS |
| `nmap` | escanear puertos |
| `diff` | comparar archivos |
| `cron` / `/etc/cron.d/` | tareas programadas |
| `chmod 600` + `ssh -i` | usar claves SSH privadas |
| `git clone/log/show/branch/tag/push` | explotar repositorios git |
| setuid (`./binario cmd`) | ejecutar como otro usuario |
| `$0`, vim `:shell`, tecla `v` en `more` | escapes de shells/paginadores |