# Changelog

## [0.8.0](https://github.com/jpe-ansible/ansible-collection-home-assistant/compare/0.7.0...0.8.0) (2026-12-31)


### Features

* **bambuddy:** set how long the library trash keeps files ([#55](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/55)) ([04175dc](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/04175dc9b72166b2bc1ce4dc5100f6ffc2089b16))

## [0.7.0](https://github.com/jpe-ansible/ansible-collection-home-assistant/compare/0.6.4...0.7.0) (2026-12-31)


### Features

* **bambuddy:** set how long sensor history is kept ([#53](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/53)) ([a2a95ba](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/a2a95bab4807c82cd1afc41b6d71bb9ed8aab281))

## [0.6.4](https://github.com/jpe-ansible/ansible-collection-home-assistant/compare/0.6.3...0.6.4) (2026-12-29)


### Bug Fixes

* **home-assistant:** reconcile managed service configuration ([#50](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/50)) ([412c1e2](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/412c1e26933eb6cebc4a2955b690840e55667f14))

## [0.6.3](https://github.com/jpe-ansible/ansible-collection-home-assistant/compare/0.6.2...0.6.3) (2026-12-29)


### Bug Fixes

* **galaxy:** ship only the files of the collection ([#48](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/48)) ([69ae5af](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/69ae5affaa58915ed67e793402012dbcef540834))

## [0.6.2](https://github.com/jpe-ansible/ansible-collection-home-assistant/compare/0.6.1...0.6.2) (2026-12-27)


### Performance

* **ci:** run Ansible lint once ([#46](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/46)) ([c13288e](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/c13288e3a6da02f3c7030804b69425703d52d9f3))

## [0.6.1](https://github.com/jpe-ansible/ansible-collection-home-assistant/compare/0.6.0...0.6.1) (2026-12-27)


### Bug Fixes

* **ci:** install the collection that the Molecule driver needs ([#45](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/45)) ([f2a9158](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/f2a91582ff3239396aa742e0a2729151cd854c2a))
* tag releases without a prefix ([#43](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/43)) ([4075359](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/407535975f417184252212991e4a2bd29cc9f16d))

## [0.6.0](https://github.com/jpe-ansible/ansible-collection-home-assistant/compare/v0.5.3...v0.6.0) (2026-12-25)


### Features

* meet the Ansible collection requirements ([#41](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/41)) ([dabb55d](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/dabb55ddeb9c6223075b015179b7e9c6aa1050cf))

## [0.5.3](https://github.com/jpe-ansible/ansible-collection-home-assistant/compare/v0.5.2...v0.5.3) (2026-12-23)


### Bug Fixes

* **bambuddy:** set the address people open Bambuddy at ([#38](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/38)) ([00c512d](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/00c512dc45c3c78db3919c06b2fe2844716b9030))

## [0.5.2](https://github.com/jpe-ansible/ansible-collection-home-assistant/compare/v0.5.1...v0.5.2) (2026-12-22)


### Bug Fixes

* **wyoming:** start one Piper thread per core of the target ([#36](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/36)) ([e596feb](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/e596feb27c49066173f227b2a3294414cbb42b40))

## [0.5.1](https://github.com/jpe-ansible/ansible-collection-home-assistant/compare/v0.5.0...v0.5.1) (2026-12-22)


### Bug Fixes

* **home_assistant:** deploy Home Assistant 2026.12.3 ([#33](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/33)) ([f9d185b](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/f9d185b30c082ef7d7fcad3743809809224182f2))
* **home_assistant:** wait for startup before staging http settings ([#34](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/34)) ([a607e26](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/a607e263f36274c34a987d8b251c2ff527f2ba6f))

## [0.5.0](https://github.com/jpe-ansible/ansible-collection-home-assistant/compare/v0.4.1...v0.5.0) (2026-12-19)


### Features

* **bambuddy:** add a role for Bambuddy and its slicer sidecar ([#30](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/30)) ([4308e45](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/4308e45eac7f59d51c236ad46f07b74a2794c56e))

## [0.4.1](https://github.com/jpe-ansible/ansible-collection-home-assistant/compare/v0.4.0...v0.4.1) (2026-12-13)


### Bug Fixes

* **home_assistant:** install the pip module's packaging requirement ([#27](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/27)) ([6c6661d](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/6c6661d0f736b3cb04e288f1e215cb91b43553f4))

## [0.4.0](https://github.com/jpe-ansible/ansible-collection-home-assistant/compare/v0.3.0...v0.4.0) (2026-12-13)


### Features

* **airconnect:** add the AirConnect AirPlay bridge role ([#23](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/23)) ([1e0ed90](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/1e0ed90d9e910d5d80099824011fb21aa705d7df))
* **esphome:** add the ESPHome dashboard role ([#16](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/16)) ([c19e604](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/c19e604b845f3663b68e0526083b310fb0600c7b))
* **home_assistant:** manage reverse-proxy http settings over the WebSocket API ([#24](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/24)) ([3aaa3e5](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/3aaa3e5339fd216b116545e6c0c78c916bd56cae))
* **matter_server:** add the Matter Server role ([#25](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/25)) ([e05546c](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/e05546c9c9ffc1ee42873baf340371edc85feaec))
* **mosquitto:** add the Eclipse Mosquitto role ([#15](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/15)) ([f950104](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/f950104ff6c409fa29fd5e38ad4f4016f2ea07e6))
* **music_assistant:** add the Music Assistant role ([#21](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/21)) ([cbf7dbc](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/cbf7dbc68d6dde9c7ce0515e73b970fb15cdfcbc))


### Bug Fixes

* guard role file tasks on facts, not ansible_check_mode ([#20](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/20)) ([d950b0b](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/d950b0bdc56fb9d581426e82f484dedb755d2626))

## [0.3.0](https://github.com/jpe-ansible/ansible-collection-home-assistant/compare/v0.2.0...v0.3.0) (2026-12-13)


### Features

* **home_assistant:** wait for the web port after deploy ([#5](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/5)) ([8e24bd3](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/8e24bd37e654951c86ac96c10e2183ec364df575))
* **ring_mqtt:** add the ring-mqtt role ([#4](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/4)) ([630d1ea](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/630d1eaa222cd01d8c41a8f8f17e357766b617a3))
* **wyoming:** add the Wyoming speech services role ([#14](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/14)) ([96a8f03](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/96a8f03ddb8b5e9ff2b238d63df2f7e37eab69aa))


### Bug Fixes

* **home_assistant:** match the sibling roles' check-mode and restart behaviour ([#9](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/9)) ([a8c6762](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/a8c676270a261e5fc6842152eb6efc8e613fbd79))

## [0.2.0](https://github.com/jpe-ansible/ansible-collection-home-assistant/compare/v0.1.0...v0.2.0) (2026-12-13)


### Features

* **home_assistant:** add the Home Assistant Container role ([#1](https://github.com/jpe-ansible/ansible-collection-home-assistant/issues/1)) ([2f0d95e](https://github.com/jpe-ansible/ansible-collection-home-assistant/commit/2f0d95ee737fd845bcdcda94c3824bd0221fdea3))

## Changelog

Release history is maintained by release-please.
