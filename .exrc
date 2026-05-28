-- Kartoza World QGIS Plugin - Neovim project config
-- Leader + p prefix for all project shortcuts

local wk = require("which-key")

wk.add({
  { "<leader>p", group = "Project" },
  { "<leader>pt", "<cmd>!nix run .#test<cr>", desc = "Run tests" },
  { "<leader>pl", "<cmd>!nix run .#lint<cr>", desc = "Run linters" },
  { "<leader>pf", "<cmd>!nix run .#format<cr>", desc = "Format code" },
  { "<leader>pb", "<cmd>!nix run .#package<cr>", desc = "Build plugin ZIP" },
  { "<leader>pi", "<cmd>!nix run .#install<cr>", desc = "Install to QGIS" },
  { "<leader>pd", "<cmd>!nix run .#docs<cr>", desc = "Build docs" },
  { "<leader>pq", "<cmd>!qgis &<cr>", desc = "Launch QGIS" },
})
