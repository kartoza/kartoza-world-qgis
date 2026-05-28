-- Project-specific Neovim configuration for Kartoza World QGIS Plugin

-- Set Python path for QGIS imports
vim.g.python3_host_prog = vim.fn.system("which python3"):gsub("\n", "")

-- Auto-format on save with ruff
vim.api.nvim_create_autocmd("BufWritePost", {
  pattern = "*.py",
  callback = function()
    vim.fn.system("ruff check --fix " .. vim.fn.expand("%:p"))
    vim.cmd("edit")
  end,
})
