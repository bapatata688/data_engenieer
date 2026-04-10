import re

extensiones = ["@gmail", "@hotmail", "@yahoo"]
opciones_extensiones = "|".join([re.escape(extension) for extension in extensiones])
dominios = [".com", ".org", ".net"]
opciones_dominios = "|".join([re.escape(dominio) for dominio in dominios])
patron_dominios = rf"\d{{1,20}}({opciones_extensiones})({opciones_dominios})"
test = input("ingrese un correo: ")
if re.match(patron_dominios, test):
    print(f"texto coincide {patron_dominios}")
else:
    print(f"texto no coincide {patron_dominios}")
