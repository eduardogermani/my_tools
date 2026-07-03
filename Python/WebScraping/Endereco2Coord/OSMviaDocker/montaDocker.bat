docker run -d -e PBF_URL=file:///data/sao-paulo-latest.osm.pbf -v ${PWD}:/data -p 8080:8080 --name nominatim --restart always mediagis/nominatim:4.4
