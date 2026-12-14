let loqui = import loqui in
{
  registries = {
    loqui = {
      git = "github:srnnkls/loqui",
    },
  },
}
& loqui.common
& loqui.rust
& {
  cargo = {
    package = {
      repository = "https://github.com/srnnkls/satz",
    },
  },
  ci.workflow.jobs.gate.strategy.matrix.os = ["ubuntu-latest"],
  mise.tasks."test:cargo" = {
    description = "Run the Cargo workspace's tests",
    depends = ["model"],
    run = "cargo test --workspace",
  },
  license = {
    terms = 'Mit { holder = "Sören Nikolaus", year = "2026" },
  },
}
