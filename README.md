### Functii
- allowed_file(): Functie care verifica daca un fișier încarcat are o extensie permisa conform configuratiei
- create_thumbnail(): Functie care creeaza o miniatura pentru o imagine încarcata pentru o afisare rapida in galerie
- index(): Ruta pentru afisarea paginii principale, care prezinta galeriile de imagini disponibile
- about(): Ruta pentru pagina de about me
- login(): Ruta pentru pagina de autentificare a utilizatorului
- logout(): Ruta pentru deconectarea utilizatorului si eliminarea sesiunii active.
- upload(): Ruta pentru incarcarea de noi imagini
- delete_gallery(): Ruta pentru stergerea unei galerii intregi de imagini
- Pentru vizualizarea fotografiilor, se foloseste o pagina separata image_page.html, care afiseaza imaginea in dimensiunea sa completa

### Biblioteci
Aplicația foloseste urmatoarele biblioteci terte:

- Flask: Framework web pentru construirea aplicatiilor web in Python
- Bootstrap: Framework frontend pentru stilizare si aspect
- Jinja2: Motor de sabloane pentru generarea continutului HTML dinamic
- Werkzeug: folosit pentru secure_filename pentru a folosi
un nume sigur pentru imagini in sistemul de fisiere