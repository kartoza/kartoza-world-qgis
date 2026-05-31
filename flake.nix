{
  description = "Kartoza World QGIS Plugin development environment";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
    flake-utils.url = "github:numtide/flake-utils";
  };

  outputs = { self, nixpkgs, flake-utils }:
    flake-utils.lib.eachDefaultSystem (system:
      let
        pkgs = nixpkgs.legacyPackages.${system};
        pythonPkgs = pkgs.python3Packages;
      in
      {
        devShells.default = pkgs.mkShell {
          buildInputs = [
            pkgs.qgis
            pkgs.python3
            pythonPkgs.pytest
            pythonPkgs.black
            pythonPkgs.ruff
            pythonPkgs.isort
            pkgs.gdal
            pkgs.pre-commit
            pkgs.gh
            pkgs.git
            pkgs.zip
            pkgs.mkdocs
          ];

          shellHook = ''
            echo "Kartoza World QGIS Plugin dev environment"
            echo "Available commands:"
            echo "  nix run .#test     - Run tests"
            echo "  nix run .#lint     - Run linters"
            echo "  nix run .#format   - Format code"
            echo "  nix run .#package  - Build plugin ZIP"
            echo "  nix run .#docs     - Build documentation"
            echo "  nix run .#install  - Install plugin to QGIS"
          '';
        };

        apps = {
          test = flake-utils.lib.mkApp {
            drv = pkgs.writeShellScriptBin "test" ''
              cd ${toString ./.}
              ${pythonPkgs.pytest}/bin/pytest tests/ -v
            '';
          };

          lint = flake-utils.lib.mkApp {
            drv = pkgs.writeShellScriptBin "lint" ''
              cd ${toString ./.}
              ${pythonPkgs.ruff}/bin/ruff check kartoza_world/ tests/
              ${pythonPkgs.black}/bin/black --check kartoza_world/ tests/
            '';
          };

          format = flake-utils.lib.mkApp {
            drv = pkgs.writeShellScriptBin "format" ''
              cd ${toString ./.}
              ${pythonPkgs.ruff}/bin/ruff check --fix kartoza_world/ tests/
              ${pythonPkgs.black}/bin/black kartoza_world/ tests/
              ${pythonPkgs.isort}/bin/isort kartoza_world/ tests/
            '';
          };

          package = flake-utils.lib.mkApp {
            drv = pkgs.writeShellScriptBin "package" ''
              cd ${toString ./.}
              rm -f kartoza-world.zip
              ${pkgs.zip}/bin/zip -r kartoza-world.zip kartoza_world/ \
                -x "kartoza_world/__pycache__/*" \
                -x "kartoza_world/*.pyc"
              echo "Created kartoza-world.zip"
            '';
          };

          docs = flake-utils.lib.mkApp {
            drv = pkgs.writeShellScriptBin "docs" ''
              cd ${toString ./.}
              ${pkgs.mkdocs}/bin/mkdocs build
              echo "Docs built in site/"
            '';
          };

          install = flake-utils.lib.mkApp {
            drv = pkgs.writeShellScriptBin "install" ''
              PLUGIN_DIR="''${HOME}/.local/share/QGIS/QGIS3/profiles/default/python/plugins/kartoza_world"
              mkdir -p "$PLUGIN_DIR"
              cp -r ${toString ./.}/kartoza_world/* "$PLUGIN_DIR/"
              echo "Plugin installed to $PLUGIN_DIR"
              echo "Restart QGIS to load the plugin."
            '';
          };
        };
      }
    );
}
