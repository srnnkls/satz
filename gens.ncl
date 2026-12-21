let loqui = import loqui in
{
  gens = "0.3.2",
  registries = {
    loqui = {
      git = "github:srnnkls/loqui",
    },
  },
}
& loqui.common
& {
  license = {
    terms = 'Mit { holder = "Sören Nikolaus", year = "2026" },
  },
}
& loqui.rust
& {
  cargo = {
    package = {
      repository = "https://github.com/srnnkls/satz",
    },
  },
  mise.tasks."test:cargo" = {
    description = "Run the Cargo workspace's tests",
    depends = ["model"],
    run = "cargo test --workspace",
  },
}
& loqui.ci
& loqui.git
& {
  github-actions.workflow.jobs.gate.strategy.matrix.os = ["ubuntu-latest"],
}
