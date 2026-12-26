# Todas las instituciones de la web: id, archivo de datos, su web, cómo se llama en el historial y si declara los bienes uno a uno (det) o solo las sumas.
W='https://www.congreso.es'
INST=[('congreso','congreso-15',W,'Congreso, XV legislatura',1),('andalucia','andalucia-13','https://www.parlamentodeandalucia.es','Andalucía, XIII legislatura',1),('cataluna','cataluna-15','https://www.parlament.cat','Cataluña, XV legislatura',1),('canarias','canarias-11','https://www.parcan.es','Canarias, XI legislatura',1),('larioja','larioja-11','https://www.parlamento-larioja.org','La Rioja, XI legislatura',0),
('galicia','galicia-12','https://www.parlamentodegalicia.gal','Galicia, XII legislatura',1),('extremadura','extremadura-12','https://www.asambleaex.es','Extremadura, XII legislatura',1),('madrid','madrid-13','https://www.asambleamadrid.es','Comunidad de Madrid, XIII legislatura',1)]
DET=[a for i,a,w,n,d in INST if d]; APROX=('congreso','canarias') # estas no dicen cuánto valen los inmuebles
