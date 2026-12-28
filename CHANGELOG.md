# Changelog

## [2.187.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.187.2...v2.187.3) (2026-12-28)


### Bug Fixes

* **llm-models:** keep the model list equal to ansible-llm ([#3915](https://github.com/dryvist/ansible-proxmox-ai/issues/3915)) ([6accfff](https://github.com/dryvist/ansible-proxmox-ai/commit/6accfff55abcee7dbd99d74288d28cc559a4fc4f))

## [2.187.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.187.1...v2.187.2) (2026-12-24)


### Bug Fixes

* **clickhouse:** refresh the wall's activity views less often ([#3902](https://github.com/dryvist/ansible-proxmox-ai/issues/3902)) ([2e1e6a8](https://github.com/dryvist/ansible-proxmox-ai/commit/2e1e6a8c31d54e6f15e5cf68ed62448c7ac4beb3))

## [2.187.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.187.0...v2.187.1) (2026-12-24)


### Bug Fixes

* **clickhouse:** stop ClickHouse logging itself ([#3899](https://github.com/dryvist/ansible-proxmox-ai/issues/3899)) ([5bcf0d4](https://github.com/dryvist/ansible-proxmox-ai/commit/5bcf0d4191a0d80b6ba80f1a4c91bbcc27b3e7fb))

## [2.187.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.186.1...v2.187.0) (2026-12-24)


### Features

* **ci:** call the shared agent workflows at v4 ([#3895](https://github.com/dryvist/ansible-proxmox-ai/issues/3895)) ([6f40c3f](https://github.com/dryvist/ansible-proxmox-ai/commit/6f40c3fbaaa60485824d6368a56a171ec2332305))

## [2.186.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.186.0...v2.186.1) (2026-12-23)


### Bug Fixes

* **hermes_agent:** schedule the twice-daily digest for jarvis ([#3890](https://github.com/dryvist/ansible-proxmox-ai/issues/3890)) ([1cf4103](https://github.com/dryvist/ansible-proxmox-ai/commit/1cf41030bdaa3637ab04849eacc92ac779974608))

## [2.186.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.185.2...v2.186.0) (2026-12-23)


### Features

* **agentgateway_docker:** serve the metrics store read-only tools ([#3887](https://github.com/dryvist/ansible-proxmox-ai/issues/3887)) ([8bc47f9](https://github.com/dryvist/ansible-proxmox-ai/commit/8bc47f9726b45a827782cbd19390d3ddbd3c6300))
* **agentgateway_docker:** serve the metrics store's read-only tools ([8bc47f9](https://github.com/dryvist/ansible-proxmox-ai/commit/8bc47f9726b45a827782cbd19390d3ddbd3c6300))


### Performance

* **ci:** spread the contract tests over more runners and all cores ([#3874](https://github.com/dryvist/ansible-proxmox-ai/issues/3874)) ([302cb5b](https://github.com/dryvist/ansible-proxmox-ai/commit/302cb5b2ba05eb21f8063c493ade086b0bedc882))

## [2.185.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.185.1...v2.185.2) (2026-12-23)


### Bug Fixes

* **llm_router:** keep prompt and response text out of the traces ([#3884](https://github.com/dryvist/ansible-proxmox-ai/issues/3884)) ([d3a1959](https://github.com/dryvist/ansible-proxmox-ai/commit/d3a19599d14c98bf3a97939db0569f148dacd5f9))


### Performance

* **inventory:** use the shared SSH readiness scan ([#3881](https://github.com/dryvist/ansible-proxmox-ai/issues/3881)) ([6f4eda9](https://github.com/dryvist/ansible-proxmox-ai/commit/6f4eda94aeb36415d0e2da142fc18672cdeeb92f))

## [2.185.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.185.0...v2.185.1) (2026-12-23)


### Bug Fixes

* **llm_router:** let the CI thinking level see the lane's own name ([#3879](https://github.com/dryvist/ansible-proxmox-ai/issues/3879)) ([38b5997](https://github.com/dryvist/ansible-proxmox-ai/commit/38b5997a9db44611b0d103c66d726ec369f6ab30))

## [2.185.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.184.1...v2.185.0) (2026-12-23)


### Features

* **hermes_agent:** deploy an agent's own skills from a private repository ([#3875](https://github.com/dryvist/ansible-proxmox-ai/issues/3875)) ([1917245](https://github.com/dryvist/ansible-proxmox-ai/commit/1917245424178c4979765bc8052fde28fe2d8a07))
* **llm_router:** record prompt text and the system prompt in traces ([#3877](https://github.com/dryvist/ansible-proxmox-ai/issues/3877)) ([2dc49ba](https://github.com/dryvist/ansible-proxmox-ai/commit/2dc49bafe7401efd48c564d4b4cccbb86040dd5d))


### Bug Fixes

* **llm_router:** pin filelock 4.6.1 ([#3876](https://github.com/dryvist/ansible-proxmox-ai/issues/3876)) ([baddca6](https://github.com/dryvist/ansible-proxmox-ai/commit/baddca60857b10b93f9ebdf0db7267bd4edd88b4))


### Performance

* **hermes_agent:** purge the unused identity in one process per profile ([#3871](https://github.com/dryvist/ansible-proxmox-ai/issues/3871)) ([3edc723](https://github.com/dryvist/ansible-proxmox-ai/commit/3edc72308337b044dccf529d65808c7b57bf5a78))

## [2.184.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.184.0...v2.184.1) (2026-12-23)


### Bug Fixes

* **crawl4ai:** name the owner of the in-memory folders ([#3868](https://github.com/dryvist/ansible-proxmox-ai/issues/3868)) ([6c9a97d](https://github.com/dryvist/ansible-proxmox-ai/commit/6c9a97da624b088f66d4d99b1a8fc038d69b2fe2))
* **llm-router:** set the CI thinking level by the requested name ([#3867](https://github.com/dryvist/ansible-proxmox-ai/issues/3867)) ([0d073da](https://github.com/dryvist/ansible-proxmox-ai/commit/0d073da48e421b95aa19d22a14416e64842fb8da))

## [2.184.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.183.0...v2.184.0) (2026-12-23)


### Features

* **hermes_agent:** read the list conversations from the LIST_CHANNELS setting ([#3864](https://github.com/dryvist/ansible-proxmox-ai/issues/3864)) ([36c95fa](https://github.com/dryvist/ansible-proxmox-ai/commit/36c95fab875e5ac60a82a50adb2b7a464e195029))


### Bug Fixes

* **hermes_agent:** register the Home Assistant MCP server as smart_home ([#3860](https://github.com/dryvist/ansible-proxmox-ai/issues/3860)) ([0fce717](https://github.com/dryvist/ansible-proxmox-ai/commit/0fce717121c8b9980feebc59fc18a15507eb0d73))

## [2.183.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.182.1...v2.183.0) (2026-12-23)


### Features

* **llm_router:** set low reasoning effort for the critical lane ([#3861](https://github.com/dryvist/ansible-proxmox-ai/issues/3861)) ([ad0e513](https://github.com/dryvist/ansible-proxmox-ai/commit/ad0e513daa1540f7ac9ab4967019cdf520317671))

## [2.182.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.182.0...v2.182.1) (2026-12-23)


### Bug Fixes

* **hermes_agent:** read the list conversations from the agent's inventory entry ([96d68fb](https://github.com/dryvist/ansible-proxmox-ai/commit/96d68fb774f6c69eb93a242f08e192d0734712bd))
* **hermes_agent:** read the list conversations from the inventory entry ([#3857](https://github.com/dryvist/ansible-proxmox-ai/issues/3857)) ([96d68fb](https://github.com/dryvist/ansible-proxmox-ai/commit/96d68fb774f6c69eb93a242f08e192d0734712bd))

## [2.182.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.181.0...v2.182.0) (2026-12-23)


### Features

* **llm-router:** set the shared start labels on the traces ([#3847](https://github.com/dryvist/ansible-proxmox-ai/issues/3847)) ([2bb8637](https://github.com/dryvist/ansible-proxmox-ai/commit/2bb863770176d30bc64f90fd288effebdfca5472))


### Bug Fixes

* **llm-router:** keep prompt text out of the traces ([#3851](https://github.com/dryvist/ansible-proxmox-ai/issues/3851)) ([24c8dc0](https://github.com/dryvist/ansible-proxmox-ai/commit/24c8dc04187da2536de4de7875d8879665d3fda6))

## [2.181.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.180.0...v2.181.0) (2026-12-23)


### Features

* **hermes_agent:** answer list comments and read tool lists at each start ([#3848](https://github.com/dryvist/ansible-proxmox-ai/issues/3848)) ([79e9420](https://github.com/dryvist/ansible-proxmox-ai/commit/79e9420699d41b1d5e608cb0d28ac2f358d9cff8))


### Bug Fixes

* **hindsight_docker:** label the image without tag and digest ([#3852](https://github.com/dryvist/ansible-proxmox-ai/issues/3852)) ([877a233](https://github.com/dryvist/ansible-proxmox-ai/commit/877a2339d19f3e28bfab503cb34b5e550f47cc9f))

## [2.180.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.179.0...v2.180.0) (2026-12-23)


### Features

* **hindsight_docker:** set the shared telemetry labels at start ([#3844](https://github.com/dryvist/ansible-proxmox-ai/issues/3844)) ([e7703bf](https://github.com/dryvist/ansible-proxmox-ai/commit/e7703bfed7503e5956709ddc1b3dfbdd94116469))

## [2.179.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.178.1...v2.179.0) (2026-12-23)


### Features

* **llm-router:** carry the text in the traces and let the critical lane reason ([#3843](https://github.com/dryvist/ansible-proxmox-ai/issues/3843)) ([0135700](https://github.com/dryvist/ansible-proxmox-ai/commit/0135700100681f3cf9f65268c1a4220234f51e21))
* **llm-router:** use the ticket system MCP server for the ticket agents ([#3780](https://github.com/dryvist/ansible-proxmox-ai/issues/3780)) ([bf27632](https://github.com/dryvist/ansible-proxmox-ai/commit/bf2763204682773b6ae761f2436acdc0885403b5))
* **llm-router:** use the ticket system's own MCP server for the ticket agents ([bf27632](https://github.com/dryvist/ansible-proxmox-ai/commit/bf2763204682773b6ae761f2436acdc0885403b5))

## [2.178.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.178.0...v2.178.1) (2026-12-23)


### Bug Fixes

* **hermes_agent:** pin nix-hermes v0.39.1 ([#3840](https://github.com/dryvist/ansible-proxmox-ai/issues/3840)) ([0efb1ff](https://github.com/dryvist/ansible-proxmox-ai/commit/0efb1ff6154a2cc047734ae9f3185560978bb8ab))

## [2.178.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.177.1...v2.178.0) (2026-12-23)


### Features

* **hermes:** switch the web-reader profile on ([#3836](https://github.com/dryvist/ansible-proxmox-ai/issues/3836)) ([9df4a68](https://github.com/dryvist/ansible-proxmox-ai/commit/9df4a68c7b0b4bd10b5a461fbaa5cd64d960557d))


### Bug Fixes

* **langfuse_docker:** keep every blob-storage file-log row ([#3834](https://github.com/dryvist/ansible-proxmox-ai/issues/3834)) ([729323c](https://github.com/dryvist/ansible-proxmox-ai/commit/729323c93177ae47c622541025812adb6138a030))

## [2.177.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.177.0...v2.177.1) (2026-12-23)


### Bug Fixes

* **hermes:** read the Slack channel list in check mode ([#3831](https://github.com/dryvist/ansible-proxmox-ai/issues/3831)) ([5bb6ae0](https://github.com/dryvist/ansible-proxmox-ai/commit/5bb6ae0323f076c56704cb814fea1e9b82038dd3))

## [2.177.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.176.0...v2.177.0) (2026-12-23)


### Features

* **hermes:** add the locked web-reader profile ([#3824](https://github.com/dryvist/ansible-proxmox-ai/issues/3824)) ([999495e](https://github.com/dryvist/ansible-proxmox-ai/commit/999495ed91372a25795c0f3aac26d1d10e705660))


### Bug Fixes

* **hermes:** gate the web-reader profile until its key is seeded ([#3829](https://github.com/dryvist/ansible-proxmox-ai/issues/3829)) ([ecb671f](https://github.com/dryvist/ansible-proxmox-ai/commit/ecb671fafa86d4210d24d426f5f77211adfb76a5))

## [2.176.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.175.0...v2.176.0) (2026-12-23)


### Features

* **ci:** check the router against the shared contracts before a push ([#3796](https://github.com/dryvist/ansible-proxmox-ai/issues/3796)) ([666358d](https://github.com/dryvist/ansible-proxmox-ai/commit/666358d140750f172f6c14e67e19e5ad88330501))
* **hermes_agent:** file one task for Splunk's most frequent own errors ([#3802](https://github.com/dryvist/ansible-proxmox-ai/issues/3802)) ([d3089c7](https://github.com/dryvist/ansible-proxmox-ai/commit/d3089c7030695d2eaaa05cc451e29b5d1206fe78))
* **hermes:** connect jarvis to bambuddy ([#3799](https://github.com/dryvist/ansible-proxmox-ai/issues/3799)) ([af5fec4](https://github.com/dryvist/ansible-proxmox-ai/commit/af5fec4f58520dfa769eedb35443d23c8d7a64cf))
* **hermes:** connect jarvis to home assistant ([#3781](https://github.com/dryvist/ansible-proxmox-ai/issues/3781)) ([72b720a](https://github.com/dryvist/ansible-proxmox-ai/commit/72b720af0d53bbd34607f63af3cc71739baf5f98))
* **hermes:** give Jarvis his bundle, digest duties, board and skill approval ([#3820](https://github.com/dryvist/ansible-proxmox-ai/issues/3820)) ([adb36f8](https://github.com/dryvist/ansible-proxmox-ai/commit/adb36f868503bb8ea6215a95a8e04074186b8d41))
* **llm-router:** keep task descriptions out of the tracker agents' updates ([#3794](https://github.com/dryvist/ansible-proxmox-ai/issues/3794)) ([6a49193](https://github.com/dryvist/ansible-proxmox-ai/commit/6a4919392c488386781ccfbc03251e98927d6470))
* **llm-router:** serve the crawl4ai reader to the web-reader profile ([#3756](https://github.com/dryvist/ansible-proxmox-ai/issues/3756)) ([b794218](https://github.com/dryvist/ansible-proxmox-ai/commit/b794218f6720e0a74fdc829c41c20a55b8e87f32))
* **llm-serving:** serve a decision model and a small coder on the smaller GPU ([#3811](https://github.com/dryvist/ansible-proxmox-ai/issues/3811)) ([3bb1c02](https://github.com/dryvist/ansible-proxmox-ai/commit/3bb1c0241bc61db228c0582831d37174260a2953))
* **phoenix_docker:** keep every trace ([#3825](https://github.com/dryvist/ansible-proxmox-ai/issues/3825)) ([248585b](https://github.com/dryvist/ansible-proxmox-ai/commit/248585b1e2a321d7c8df874f0947e6fb45741a78))


### Bug Fixes

* **agent_guest:** use the current GitHub login in the repository allowlist ([#3801](https://github.com/dryvist/ansible-proxmox-ai/issues/3801)) ([210e0d8](https://github.com/dryvist/ansible-proxmox-ai/commit/210e0d801cdcadde81ff444fc4d91b3ec3530d07))
* **hermes_agent:** check the maintenance-window agent's replies ([#3804](https://github.com/dryvist/ansible-proxmox-ai/issues/3804)) ([0382721](https://github.com/dryvist/ansible-proxmox-ai/commit/038272145be1eb1996923a5cd55b1cabdbf22c7a))
* **hermes_agent:** install the mobile connector from the official plugin repository ([#3812](https://github.com/dryvist/ansible-proxmox-ai/issues/3812)) ([b0ad1d1](https://github.com/dryvist/ansible-proxmox-ai/commit/b0ad1d17b0310f9737cc39fe4413796021d70bdc))
* **hermes_agent:** leave the posting rules out of the window sweep ([#3805](https://github.com/dryvist/ansible-proxmox-ai/issues/3805)) ([3d2ac30](https://github.com/dryvist/ansible-proxmox-ai/commit/3d2ac30b6d6c97480641f4ac8e68357df837c120))
* **hermes_agent:** pin nix-hermes v0.38.1 ([#3803](https://github.com/dryvist/ansible-proxmox-ai/issues/3803)) ([25b1174](https://github.com/dryvist/ansible-proxmox-ai/commit/25b117471a566afac2613ab372a15a4bd31d4c74))
* **hermes:** give the address checks a true or false result ([#3808](https://github.com/dryvist/ansible-proxmox-ai/issues/3808)) ([fc3e35c](https://github.com/dryvist/ansible-proxmox-ai/commit/fc3e35c548c457c2518fa4da3dc687d9f063ef01))
* **hermes:** give the task expert only the tools it uses ([#3819](https://github.com/dryvist/ansible-proxmox-ai/issues/3819)) ([d940522](https://github.com/dryvist/ansible-proxmox-ai/commit/d940522de7eb78d661a9f713254901e8a26b27cc))
* **hermes:** let the task expert and the incident responder think ([#3817](https://github.com/dryvist/ansible-proxmox-ai/issues/3817)) ([02ec252](https://github.com/dryvist/ansible-proxmox-ai/commit/02ec252b832fad34babe82635f510614c607c6f7))
* **hermes:** let the tracker clerks and the windows agent think ([#3814](https://github.com/dryvist/ansible-proxmox-ai/issues/3814)) ([8d9622d](https://github.com/dryvist/ansible-proxmox-ai/commit/8d9622d52a19756030b2a385f9781f5ea470652f))
* **hermes:** let the tracker clerks answer without external memory ([#3826](https://github.com/dryvist/ansible-proxmox-ai/issues/3826)) ([2fd315d](https://github.com/dryvist/ansible-proxmox-ai/commit/2fd315d199bdef2f7f286df29096013460203fe3))
* **hermes:** return the installer cache and telemetry to the runtime user ([#3815](https://github.com/dryvist/ansible-proxmox-ai/issues/3815)) ([a37def1](https://github.com/dryvist/ansible-proxmox-ai/commit/a37def14d8b55a9e70b13bfbcbbe5c79b1591c86))
* **hermes:** return the installer's cache and telemetry to the runtime user ([a37def1](https://github.com/dryvist/ansible-proxmox-ai/commit/a37def14d8b55a9e70b13bfbcbbe5c79b1591c86))
* **hermes:** schedule fleet-health in the agent's own home ([#3822](https://github.com/dryvist/ansible-proxmox-ai/issues/3822)) ([72e6029](https://github.com/dryvist/ansible-proxmox-ai/commit/72e602915ac1d74f9cad7262853ba957da387cda))
* **hermes:** withdraw a scheduled job when its row is deleted ([#3821](https://github.com/dryvist/ansible-proxmox-ai/issues/3821)) ([38e4017](https://github.com/dryvist/ansible-proxmox-ai/commit/38e401718553ffc8e19ee2e88ee0cdcd755b18ee))
* **llm_router:** reach the decision model and the coder through the router ([#3823](https://github.com/dryvist/ansible-proxmox-ai/issues/3823)) ([daba332](https://github.com/dryvist/ansible-proxmox-ai/commit/daba332de6ef54b885bea0e5cd7780a3f3677972))
* **llm_router:** send only the conversation to the decision trial ([#3818](https://github.com/dryvist/ansible-proxmox-ai/issues/3818)) ([ad75695](https://github.com/dryvist/ansible-proxmox-ai/commit/ad75695210592da41b37bced8f67d3862166d7ed))
* **llm-router:** keep each tool server's list instead of starting it again ([#3790](https://github.com/dryvist/ansible-proxmox-ai/issues/3790)) ([fe0224c](https://github.com/dryvist/ansible-proxmox-ai/commit/fe0224cd7d4becb84c991894933bd6bae87c9c6a))
* **llm-router:** use the parallel limit of a model's catalog profile ([#3798](https://github.com/dryvist/ansible-proxmox-ai/issues/3798)) ([fb7bb51](https://github.com/dryvist/ansible-proxmox-ai/commit/fb7bb512721ed890f8c1c86ef88362cc87a79b62))
* **vllm-container:** render automatic tool choice and cache-residency metrics ([#3813](https://github.com/dryvist/ansible-proxmox-ai/issues/3813)) ([b298f90](https://github.com/dryvist/ansible-proxmox-ai/commit/b298f9017bf7ff075b425ce46b5f219fd18750b7))


### Performance

* **ci:** finish the role self-checks inside their time limit ([#3807](https://github.com/dryvist/ansible-proxmox-ai/issues/3807)) ([0706558](https://github.com/dryvist/ansible-proxmox-ai/commit/07065581f42cac3d144d75c2c6b1aae174d733cb))
* **ci:** run the router contracts one per core ([#3806](https://github.com/dryvist/ansible-proxmox-ai/issues/3806)) ([80401d4](https://github.com/dryvist/ansible-proxmox-ai/commit/80401d45cee2eadd192df3516694a62588ae3fa3))
* **ci:** share the hermes_agent self-checks between two jobs ([#3810](https://github.com/dryvist/ansible-proxmox-ai/issues/3810)) ([fde2e1e](https://github.com/dryvist/ansible-proxmox-ai/commit/fde2e1ec3d1cc931d9c87ffce819b3c84ad8e710))
* **ci:** weigh the router contract jobs by measured seconds ([#3809](https://github.com/dryvist/ansible-proxmox-ai/issues/3809)) ([72acaa2](https://github.com/dryvist/ansible-proxmox-ai/commit/72acaa27eb98f43d2cb8e35f205ebe8e296efd02))

## [2.175.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.174.0...v2.175.0) (2026-12-22)


### Features

* **hermes:** add the ansible-code profile behind its key switch ([#3782](https://github.com/dryvist/ansible-proxmox-ai/issues/3782)) ([b2bcc2a](https://github.com/dryvist/ansible-proxmox-ai/commit/b2bcc2aa06f803449fc8fe871c9b3d89cf13116b))


### Bug Fixes

* **hermes_agent:** let Hermes read every profile prompt in full ([#3789](https://github.com/dryvist/ansible-proxmox-ai/issues/3789)) ([2976fd5](https://github.com/dryvist/ansible-proxmox-ai/commit/2976fd5618b60ea7e22d899cc7d609aa4906dd03))


### Performance

* **hermes_agent:** start tool servers from their cached lists ([#3791](https://github.com/dryvist/ansible-proxmox-ai/issues/3791)) ([7122f0e](https://github.com/dryvist/ansible-proxmox-ai/commit/7122f0e87862f295bb592f5a6488e9083f4de9ee))

## [2.174.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.173.0...v2.174.0) (2026-12-22)


### Features

* **llm-router:** answer the small capability from the medium model ([#3766](https://github.com/dryvist/ansible-proxmox-ai/issues/3766)) ([90a0c1b](https://github.com/dryvist/ansible-proxmox-ai/commit/90a0c1b04490f8d17c5b2b6e5f35580531c2daa8))


### Bug Fixes

* **hermes:** let Semaphore queue a converge instead of refusing it ([#3779](https://github.com/dryvist/ansible-proxmox-ai/issues/3779)) ([77ab6e0](https://github.com/dryvist/ansible-proxmox-ai/commit/77ab6e07bd5f70dc678f0860c8a36abe092eb370))

## [2.173.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.172.0...v2.173.0) (2026-12-22)


### Features

* **docker_engine:** pull through the registry caches behind the proxy ([#3773](https://github.com/dryvist/ansible-proxmox-ai/issues/3773)) ([3bbbcf4](https://github.com/dryvist/ansible-proxmox-ai/commit/3bbbcf42062346885baeb81b01ce463b52628f22))
* **hermes:** back every tracker clerk reply with its tool results ([#3770](https://github.com/dryvist/ansible-proxmox-ai/issues/3770)) ([3109992](https://github.com/dryvist/ansible-proxmox-ai/commit/31099923583b8122e1dc92abd392591e0ae6994f))
* **llm-router:** answer the small capability from the medium model ([#3778](https://github.com/dryvist/ansible-proxmox-ai/issues/3778)) ([97c14b1](https://github.com/dryvist/ansible-proxmox-ai/commit/97c14b150f54d491b2a4a0667638a70c9ba06814))


### Bug Fixes

* **llm-router:** run the proxy on the asyncio event loop ([#3775](https://github.com/dryvist/ansible-proxmox-ai/issues/3775)) ([0c8b8f7](https://github.com/dryvist/ansible-proxmox-ai/commit/0c8b8f70ce61bf369e278954a2e78b514f7c0534))

## [2.172.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.171.0...v2.172.0) (2026-12-22)


### Features

* **llm-router:** accept only arguments that reach every Semaphore template ([#3767](https://github.com/dryvist/ansible-proxmox-ai/issues/3767)) ([37e5f8a](https://github.com/dryvist/ansible-proxmox-ai/commit/37e5f8af792da694e34e7edaea1ec1021926e442))


### Bug Fixes

* **hermes:** enable the tracker profiles ([#3712](https://github.com/dryvist/ansible-proxmox-ai/issues/3712)) ([0567fe6](https://github.com/dryvist/ansible-proxmox-ai/commit/0567fe655466c63845403e117605a71dbe27ca11))
* **hermes:** make semaphore-converge pass and check host limits ([#3754](https://github.com/dryvist/ansible-proxmox-ai/issues/3754)) ([c3a6930](https://github.com/dryvist/ansible-proxmox-ai/commit/c3a69301ea2bad28ed87816754eea085655321c7))
* **hermes:** read the prompt catalog over Git and refuse a stale copy ([#3761](https://github.com/dryvist/ansible-proxmox-ai/issues/3761)) ([3324602](https://github.com/dryvist/ansible-proxmox-ai/commit/3324602cfbb2ad5bc4450bd251547d7d1a9c4a39))
* **openbao-secrets:** read the Jarvis Slack credentials from the Slack zone ([#3768](https://github.com/dryvist/ansible-proxmox-ai/issues/3768)) ([795c8ce](https://github.com/dryvist/ansible-proxmox-ai/commit/795c8ce7a26d08ed9b8d2aef47ef31fe004627eb))
* **squid:** match allowed domains by name only ([#3769](https://github.com/dryvist/ansible-proxmox-ai/issues/3769)) ([2718ed5](https://github.com/dryvist/ansible-proxmox-ai/commit/2718ed538664703e5feae8d5c81777eee9e9cf77))

## [2.171.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.170.0...v2.171.0) (2026-12-22)


### Features

* **crawl4ai_docker:** fetch and search through the forward proxy ([#3745](https://github.com/dryvist/ansible-proxmox-ai/issues/3745)) ([97a0fd0](https://github.com/dryvist/ansible-proxmox-ai/commit/97a0fd06328a128c71c3b9761572a8f1c00b89f4))


### Bug Fixes

* **hermes:** let an assigned task end done or go back with what is missing ([#3763](https://github.com/dryvist/ansible-proxmox-ai/issues/3763)) ([4de0ec5](https://github.com/dryvist/ansible-proxmox-ai/commit/4de0ec581a7a2356e719308f8f78e1b8008e50d0))

## [2.170.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.169.0...v2.170.0) (2026-12-22)


### Features

* **llm-models:** register decision model and small coder files ([#3755](https://github.com/dryvist/ansible-proxmox-ai/issues/3755)) ([36f8016](https://github.com/dryvist/ansible-proxmox-ai/commit/36f801638817c4dddab70a80b686a2ada9fd81b7))


### Bug Fixes

* **hermes:** keep profile files with the runtime user and align the splunk-health model ([#3752](https://github.com/dryvist/ansible-proxmox-ai/issues/3752)) ([fab8838](https://github.com/dryvist/ansible-proxmox-ai/commit/fab883817c9c997eb8d6548b05f9593cef198a9d))

## [2.169.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.168.7...v2.169.0) (2026-12-22)


### Features

* **llm-router:** add a read-only Semaphore tool tier ([#3753](https://github.com/dryvist/ansible-proxmox-ai/issues/3753)) ([25cfd15](https://github.com/dryvist/ansible-proxmox-ai/commit/25cfd15c7a68f2cb1c39cd773fbe7e4c818d86bd))


### Bug Fixes

* **hindsight:** cap reranker candidates for CPU recall ([#3746](https://github.com/dryvist/ansible-proxmox-ai/issues/3746)) ([f3b95ed](https://github.com/dryvist/ansible-proxmox-ai/commit/f3b95ed8a61d00339f06d0e514749a2ff3c4a531))
* **llm-router:** classify untrusted text on the local-only medium role ([#3748](https://github.com/dryvist/ansible-proxmox-ai/issues/3748)) ([ec96e08](https://github.com/dryvist/ansible-proxmox-ai/commit/ec96e0817c0dbf902445d0c3a83bd37e8b092ea5))
* **llm-router:** let the Hatchet work loop key call the local review alias ([#3739](https://github.com/dryvist/ansible-proxmox-ai/issues/3739)) ([b1b5b7a](https://github.com/dryvist/ansible-proxmox-ai/commit/b1b5b7a74accf9c3c1f11fb7277a8ed8200e77ad))
* **llm-serving:** remove the CPU pool scaler, which no guest uses ([#3742](https://github.com/dryvist/ansible-proxmox-ai/issues/3742)) ([fb16c4b](https://github.com/dryvist/ansible-proxmox-ai/commit/fb16c4b05518614981cf993b7ae194d7b26dee61))

## [2.168.7](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.168.6...v2.168.7) (2026-12-22)


### Bug Fixes

* **llm-models:** declare the size and task of the Q6 Qwen4 artifact ([#3747](https://github.com/dryvist/ansible-proxmox-ai/issues/3747)) ([9ca7d8d](https://github.com/dryvist/ansible-proxmox-ai/commit/9ca7d8d67f41f4f16fd90fd0a049eff80f19de27))
* **vikunja:** close tasks with a merge patch that keeps the other fields ([#3741](https://github.com/dryvist/ansible-proxmox-ai/issues/3741)) ([e466275](https://github.com/dryvist/ansible-proxmox-ai/commit/e466275b71bc30eedc6334acd51829a3bc5298aa))

## [2.168.6](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.168.5...v2.168.6) (2026-12-22)


### Bug Fixes

* **llm-router:** apply declared request limits and leave Qwen Cloud limits to the provider ([#3737](https://github.com/dryvist/ansible-proxmox-ai/issues/3737)) ([5f97b60](https://github.com/dryvist/ansible-proxmox-ai/commit/5f97b60c849806f83bcd2b7780ae45d0b0777e94))

## [2.168.5](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.168.4...v2.168.5) (2026-12-22)


### Bug Fixes

* **clickhouse:** keep ClickHouse on the 25.12 release line ([#3736](https://github.com/dryvist/ansible-proxmox-ai/issues/3736)) ([4dda9e8](https://github.com/dryvist/ansible-proxmox-ai/commit/4dda9e8c3d57982a6106e99a47c5ad4e1c64b4ab))

## [2.168.4](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.168.3...v2.168.4) (2026-12-21)


### Bug Fixes

* **clickhouse:** read one day of rows for recent activity ([#3733](https://github.com/dryvist/ansible-proxmox-ai/issues/3733)) ([f6fc213](https://github.com/dryvist/ansible-proxmox-ai/commit/f6fc213c08a95cb3036a3dbfa38fd3044fc5574c))

## [2.168.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.168.2...v2.168.3) (2026-12-21)


### Bug Fixes

* **ci:** name the push run's merge gate separately ([#3729](https://github.com/dryvist/ansible-proxmox-ai/issues/3729)) ([e70fe42](https://github.com/dryvist/ansible-proxmox-ai/commit/e70fe428dd78ea45e8d2914db8c1e106e284888a))

## [2.168.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.168.1...v2.168.2) (2026-12-21)


### Bug Fixes

* **ci:** prove router contract reach before skipping checks ([#3723](https://github.com/dryvist/ansible-proxmox-ai/issues/3723)) ([21d599c](https://github.com/dryvist/ansible-proxmox-ai/commit/21d599c7f0e34cfba1944f3df17cda72da2af6c8))


### Performance

* **ci:** run the full suite once per promotion ([#3726](https://github.com/dryvist/ansible-proxmox-ai/issues/3726)) ([f1bddd5](https://github.com/dryvist/ansible-proxmox-ai/commit/f1bddd5373d212fd9b487b64dac423412d4d6d9c))

## [2.168.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.168.0...v2.168.1) (2026-12-21)


### Bug Fixes

* **hermes:** validate Slack egress hostnames ([#3713](https://github.com/dryvist/ansible-proxmox-ai/issues/3713)) ([3176b8e](https://github.com/dryvist/ansible-proxmox-ai/commit/3176b8ea1113ce0b15e94c90faf19346aed0a59a))

## [2.168.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.167.0...v2.168.0) (2026-12-21)


### Features

* **hermes_agent:** silent-by-default cron delivery and twice-daily digests ([#3716](https://github.com/dryvist/ansible-proxmox-ai/issues/3716)) ([44987ff](https://github.com/dryvist/ansible-proxmox-ai/commit/44987ff46d4f07945ce4477fa7410e6e2a916ebf))
* **squid:** allow the Nous Portal sign-in host for every Hermes guest ([#3715](https://github.com/dryvist/ansible-proxmox-ai/issues/3715)) ([483afa0](https://github.com/dryvist/ansible-proxmox-ai/commit/483afa079b6f80d51c99ed77e7b9ea1d39cf75e5))


### Bug Fixes

* **agent-evals:** run the campaign play without privilege escalation ([#3718](https://github.com/dryvist/ansible-proxmox-ai/issues/3718)) ([b93a57d](https://github.com/dryvist/ansible-proxmox-ai/commit/b93a57dc4f9245bec654090436ab0f300ce6ac82))
* **ci:** enforce complete fallback scope and focus audited router tests ([#3710](https://github.com/dryvist/ansible-proxmox-ai/issues/3710)) ([18b6f59](https://github.com/dryvist/ansible-proxmox-ai/commit/18b6f5925f13d33e012cabbab4b749935d274b72))
* **hermes_agent:** read the Webapp switch by inventory hostname ([#3709](https://github.com/dryvist/ansible-proxmox-ai/issues/3709)) ([1b1774a](https://github.com/dryvist/ansible-proxmox-ai/commit/1b1774a6d26a1d99338994d522dd8976d2f5009c))
* **hermes_agent:** remove the retired companion UI units ([#3717](https://github.com/dryvist/ansible-proxmox-ai/issues/3717)) ([6da7927](https://github.com/dryvist/ansible-proxmox-ai/commit/6da7927f2d28e371fdd5abc8761b1c589ad9678c))
* **llm-router:** name the agent key budgets and resync key budgets every converge ([#3711](https://github.com/dryvist/ansible-proxmox-ai/issues/3711)) ([495cdc5](https://github.com/dryvist/ansible-proxmox-ai/commit/495cdc5850cb3390d3be3c695faffe0acbd8a725))
* **llm-router:** raise sandbox Qwen budget ([#3705](https://github.com/dryvist/ansible-proxmox-ai/issues/3705)) ([54096a2](https://github.com/dryvist/ansible-proxmox-ai/commit/54096a280e153decea22b3b63a925b0c17ecb52a))
* **test:** bring the scope selector hotfix back to develop ([#3720](https://github.com/dryvist/ansible-proxmox-ai/issues/3720)) ([b24e1f9](https://github.com/dryvist/ansible-proxmox-ai/commit/b24e1f996cfdaf45a0207b272d84111b4b001d4c))

## [2.167.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.166.2...v2.167.0) (2026-12-20)


### Features

* **hermes:** serve the gateway Webapp and retire unused UIs ([#3691](https://github.com/dryvist/ansible-proxmox-ai/issues/3691)) ([0c50e3a](https://github.com/dryvist/ansible-proxmox-ai/commit/0c50e3a10a0b89bf2b517018185c2cdc294304b5))

## [2.166.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.166.1...v2.166.2) (2026-12-20)


### Bug Fixes

* **ci:** cover known contract-only test directories ([#3699](https://github.com/dryvist/ansible-proxmox-ai/issues/3699)) ([e61d417](https://github.com/dryvist/ansible-proxmox-ai/commit/e61d417cd7b4509dc969936449ad1c413b52577c))

## [2.166.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.166.0...v2.166.1) (2026-12-20)


### Bug Fixes

* **hermes_agent:** route zammad-review to the local review alias ([#3698](https://github.com/dryvist/ansible-proxmox-ai/issues/3698)) ([36dc4a1](https://github.com/dryvist/ansible-proxmox-ai/commit/36dc4a16835b4d9500fbbc2013f3e97b99c044ce))

## [2.166.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.165.4...v2.166.0) (2026-12-20)


### Features

* **llm_router:** pass through all three Z.ai plan usage endpoints ([#3693](https://github.com/dryvist/ansible-proxmox-ai/issues/3693)) ([c4ba83f](https://github.com/dryvist/ansible-proxmox-ai/commit/c4ba83ffa40a4aaaa955ee8af1bbb2dab2490fd9))

## [2.165.4](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.165.3...v2.165.4) (2026-12-20)


### Bug Fixes

* **hermes_agent:** pass the guest proxy to the Notion MCP server ([#3692](https://github.com/dryvist/ansible-proxmox-ai/issues/3692)) ([1ac99fa](https://github.com/dryvist/ansible-proxmox-ai/commit/1ac99faca897da52ac3d01a4641d58a3ae3f898b))

## [2.165.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.165.2...v2.165.3) (2026-12-20)


### Bug Fixes

* **hermes_agent:** install the Notion MCP server at its pin instead of fetching it at start ([#3688](https://github.com/dryvist/ansible-proxmox-ai/issues/3688)) ([f72a017](https://github.com/dryvist/ansible-proxmox-ai/commit/f72a017acafcd0d95e4e7bbfb91d09b385b0a1ea))

## [2.165.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.165.1...v2.165.2) (2026-12-20)


### Bug Fixes

* **squid:** admit the Notion API host only for guests that declare a Notion leaf ([#3685](https://github.com/dryvist/ansible-proxmox-ai/issues/3685)) ([a1b0741](https://github.com/dryvist/ansible-proxmox-ai/commit/a1b07417e6c9c1fe2137e3af2b82bba0000fbbca))

## [2.165.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.165.0...v2.165.1) (2026-12-20)


### Bug Fixes

* **openbao-secrets:** gate the agent-evals gateway key read until its grant is applied ([#3680](https://github.com/dryvist/ansible-proxmox-ai/issues/3680)) ([b24cabc](https://github.com/dryvist/ansible-proxmox-ai/commit/b24cabc2858ad5387dcc42300d63d02a2b80e936))

## [2.165.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.164.1...v2.165.0) (2026-12-20)


### Features

* **hermes_agent:** give the YouTrack clerk its own YouTrack identity ([#3673](https://github.com/dryvist/ansible-proxmox-ai/issues/3673)) ([552bee2](https://github.com/dryvist/ansible-proxmox-ai/commit/552bee2d1e03c976ed55c2999e320c4fbb3aec77))


### Bug Fixes

* **hermes_agent:** pin nix-hermes v0.37.1 ([#3677](https://github.com/dryvist/ansible-proxmox-ai/issues/3677)) ([8bcc5aa](https://github.com/dryvist/ansible-proxmox-ai/commit/8bcc5aa6f7668debc8d3909e80b7eb3899dd6ef3))

## [2.164.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.164.0...v2.164.1) (2026-12-20)


### Bug Fixes

* **llm_router:** render zero token cost for OpenCode subscription routes ([#3670](https://github.com/dryvist/ansible-proxmox-ai/issues/3670)) ([f3d28b7](https://github.com/dryvist/ansible-proxmox-ai/commit/f3d28b7eb4a9f9c7914a0e3563be07b19d60ce0c))

## [2.164.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.163.0...v2.164.0) (2026-12-20)


### Features

* **agent-evals:** run the weekly pass 4 times and pin prompts v1.201.1 ([#3674](https://github.com/dryvist/ansible-proxmox-ai/issues/3674)) ([93c1584](https://github.com/dryvist/ansible-proxmox-ai/commit/93c1584fa9029d8bba60a2924d93a7387be2a0ed))

## [2.163.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.162.0...v2.163.0) (2026-12-20)


### Features

* **agent-evals:** run the weekly campaign as its own mode ([#3669](https://github.com/dryvist/ansible-proxmox-ai/issues/3669)) ([35c05cf](https://github.com/dryvist/ansible-proxmox-ai/commit/35c05cf96a63f2ca237b896d3360b2478cd975a1))


### Bug Fixes

* **hermes_agent:** read the Notion leaf from the shared roster for egress ([#3664](https://github.com/dryvist/ansible-proxmox-ai/issues/3664)) ([90a9a0f](https://github.com/dryvist/ansible-proxmox-ai/commit/90a9a0f552e3eeb59bbcdea908eac6d89aab0b92))

## [2.162.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.161.0...v2.162.0) (2026-12-20)


### Features

* **agent-evals:** add the nightly agent eval playbook ([#3662](https://github.com/dryvist/ansible-proxmox-ai/issues/3662)) ([1073cf0](https://github.com/dryvist/ansible-proxmox-ai/commit/1073cf01f7797edeb0d9a6b0afcaed03049cb215))

## [2.161.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.160.3...v2.161.0) (2026-12-20)


### Features

* **agentgateway:** read the agent-evals caller key from its own int leaf ([#3663](https://github.com/dryvist/ansible-proxmox-ai/issues/3663)) ([0af4ee8](https://github.com/dryvist/ansible-proxmox-ai/commit/0af4ee8924d849789e9819b51c4ac9ccdbd5f4b2))

## [2.160.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.160.2...v2.160.3) (2026-12-20)


### Bug Fixes

* **hermes_agent:** Notion MCP egress and Node.js runtime ([#3659](https://github.com/dryvist/ansible-proxmox-ai/issues/3659)) ([09a96f8](https://github.com/dryvist/ansible-proxmox-ai/commit/09a96f85eec53d1ff913de5c1b3c6393e50e4fdf))

## [2.160.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.160.1...v2.160.2) (2026-12-20)


### Bug Fixes

* **hermes_agent:** resolve the Hermes venv when the install component is skipped ([#3572](https://github.com/dryvist/ansible-proxmox-ai/issues/3572)) ([7e17757](https://github.com/dryvist/ansible-proxmox-ai/commit/7e177579d6ead8da94951dcf92a8caf5f185f864))
* **llm_router:** read the router service and config through the role in the rolling restart ([#3656](https://github.com/dryvist/ansible-proxmox-ai/issues/3656)) ([6a022dd](https://github.com/dryvist/ansible-proxmox-ai/commit/6a022dd71638ada6849d2a7887dd7ca545f8fda5))

## [2.160.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.160.0...v2.160.1) (2026-12-20)


### Bug Fixes

* **llm_router:** assert local-only Hermes keys against their profile's model ([#3653](https://github.com/dryvist/ansible-proxmox-ai/issues/3653)) ([e3c48c5](https://github.com/dryvist/ansible-proxmox-ai/commit/e3c48c5cc15123f99c2b61cfb7b6abd06de72f67))

## [2.160.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.159.0...v2.160.0) (2026-12-20)


### Features

* **llm_router:** publish the semaphore-converge agent to the Claude Code key ([#3645](https://github.com/dryvist/ansible-proxmox-ai/issues/3645)) ([fe29ced](https://github.com/dryvist/ansible-proxmox-ai/commit/fe29cedf7492d63eb0c77d8f07afc56da7b7b311))

## [2.159.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.158.0...v2.159.0) (2026-12-20)


### Features

* **hermes-agent:** turn on the YouTrack clerk eval shadow with a single-model router key ([#3648](https://github.com/dryvist/ansible-proxmox-ai/issues/3648)) ([fd1ddef](https://github.com/dryvist/ansible-proxmox-ai/commit/fd1ddefc738a50325f198814bca24128372228e7))

## [2.158.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.157.1...v2.158.0) (2026-12-20)


### Features

* **hermes-agent:** add a YouTrack clerk eval shadow on the medium model ([#3642](https://github.com/dryvist/ansible-proxmox-ai/issues/3642)) ([109d60b](https://github.com/dryvist/ansible-proxmox-ai/commit/109d60ba62abb44303a084236353f30d2a62ad5f))

## [2.157.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.157.0...v2.157.1) (2026-12-20)


### Bug Fixes

* **hermes_agent:** recheck the Nous identity purge for Hermes 0.23.6 ([#3643](https://github.com/dryvist/ansible-proxmox-ai/issues/3643)) ([41482dc](https://github.com/dryvist/ansible-proxmox-ai/commit/41482dc749657bcc0688ab86301c6c24709fc79b))
* **llm_router:** restart a member whose running unit predates its rendered config ([#3640](https://github.com/dryvist/ansible-proxmox-ai/issues/3640)) ([f21eedc](https://github.com/dryvist/ansible-proxmox-ai/commit/f21eedcf7eebd773567bc2270cfbdd1f8bfccfc9))

## [2.157.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.156.2...v2.157.0) (2026-12-20)


### Features

* **hermes-agent:** ship agent and A2A audit logs ([#3504](https://github.com/dryvist/ansible-proxmox-ai/issues/3504)) ([57a4136](https://github.com/dryvist/ansible-proxmox-ai/commit/57a4136a65491196957a1e6583ed5536c84f18e4))


### Bug Fixes

* **hermes:** give the YouTrack clerk plugins the REST base URL ([#3637](https://github.com/dryvist/ansible-proxmox-ai/issues/3637)) ([d158025](https://github.com/dryvist/ansible-proxmox-ai/commit/d15802503b32da71f7b165d3c6c86c56d97bf8a3))

## [2.156.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.156.1...v2.156.2) (2026-12-20)


### Bug Fixes

* **llm_router:** grant the Semaphore converge agent only while its key is on ([#3632](https://github.com/dryvist/ansible-proxmox-ai/issues/3632)) ([bd25d79](https://github.com/dryvist/ansible-proxmox-ai/commit/bd25d79cd0087016e343f6a3f7503ef4ed58b18b))

## [2.156.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.156.0...v2.156.1) (2026-12-20)


### Bug Fixes

* **llm_router:** carry the Hermes job label as metadata, not a routing tag ([#3631](https://github.com/dryvist/ansible-proxmox-ai/issues/3631)) ([79853a0](https://github.com/dryvist/ansible-proxmox-ai/commit/79853a053ffc41f079945d65dbc59db07421dd99))

## [2.156.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.155.0...v2.156.0) (2026-12-20)


### Features

* **llm_router:** enable the local CLI router key ([#3628](https://github.com/dryvist/ansible-proxmox-ai/issues/3628)) ([57b7be0](https://github.com/dryvist/ansible-proxmox-ai/commit/57b7be07e837f2ae923bfe1c19d0719cd2159d5e))

## [2.155.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.154.2...v2.155.0) (2026-12-20)


### Features

* **llm-router:** enable the YouTrack clerk and eval reader tiers ([#3622](https://github.com/dryvist/ansible-proxmox-ai/issues/3622)) ([2f30099](https://github.com/dryvist/ansible-proxmox-ai/commit/2f300994c2c87f097dcb6bf83a273abcfbbb3cb7))


### Bug Fixes

* **langfuse:** cap object-store sockets at 4 reads and 4 writes ([#3624](https://github.com/dryvist/ansible-proxmox-ai/issues/3624)) ([11897be](https://github.com/dryvist/ansible-proxmox-ai/commit/11897be55971d2bce8a7abfc1736790bbe282b46))

## [2.154.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.154.1...v2.154.2) (2026-12-19)


### Bug Fixes

* **hermes_agent:** one cron output guard for every profile, with one-line failure notices ([#3619](https://github.com/dryvist/ansible-proxmox-ai/issues/3619)) ([706c2a5](https://github.com/dryvist/ansible-proxmox-ai/commit/706c2a5b734cddb399e2b133a9d08a0f36b94310))

## [2.154.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.154.0...v2.154.1) (2026-12-19)


### Bug Fixes

* **hermes_agent:** reload the browser-harness daemon when its protocol is outdated ([#3616](https://github.com/dryvist/ansible-proxmox-ai/issues/3616)) ([bffaf43](https://github.com/dryvist/ansible-proxmox-ai/commit/bffaf43f441d05468d28d8f9490e36616ee8831b))

## [2.154.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.153.0...v2.154.0) (2026-12-19)


### Features

* **llm_router:** add per-account YouTrack write tiers for the clerk and eval accounts ([#3607](https://github.com/dryvist/ansible-proxmox-ai/issues/3607)) ([123ced4](https://github.com/dryvist/ansible-proxmox-ai/commit/123ced4377d8f8d49e2e4a7e975f20e94769d596))

## [2.153.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.152.1...v2.153.0) (2026-12-19)


### Features

* **llm_router:** grant a locked Hermes profile key its declared model ([#3609](https://github.com/dryvist/ansible-proxmox-ai/issues/3609)) ([7e75b26](https://github.com/dryvist/ansible-proxmox-ai/commit/7e75b261e14990d4c3602a07f5d5feaa22a19643))


### Bug Fixes

* **openbao-secrets:** gate the local-cli app read until its grant is applied ([#3606](https://github.com/dryvist/ansible-proxmox-ai/issues/3606)) ([3012277](https://github.com/dryvist/ansible-proxmox-ai/commit/30122778c3d094757474481d0a72e4f168db0aa8))

## [2.152.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.152.0...v2.152.1) (2026-12-19)


### Bug Fixes

* **hermes_agent:** pin nix-hermes v0.36.4 ([#3608](https://github.com/dryvist/ansible-proxmox-ai/issues/3608)) ([e9d5f40](https://github.com/dryvist/ansible-proxmox-ai/commit/e9d5f40cdbcebfad8ead1bb97847751de46fd890))
* **llm_router:** drop live consumer-class tags a key no longer declares ([#3594](https://github.com/dryvist/ansible-proxmox-ai/issues/3594)) ([57bc04d](https://github.com/dryvist/ansible-proxmox-ai/commit/57bc04d9df74cc136b69be4cf8473000e1716cb8))

## [2.152.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.151.0...v2.152.0) (2026-12-19)


### Features

* **llm_router:** add the local-only local-cli key ([#3582](https://github.com/dryvist/ansible-proxmox-ai/issues/3582)) ([79e7d88](https://github.com/dryvist/ansible-proxmox-ai/commit/79e7d88fb9d62590b284167d38df69e1a2f9836d))


### Bug Fixes

* **hermes_agent:** pin nix-hermes v0.36.3 ([#3600](https://github.com/dryvist/ansible-proxmox-ai/issues/3600)) ([4e5bec0](https://github.com/dryvist/ansible-proxmox-ai/commit/4e5bec02a3247dd2b0b5c6ab255cd346666107f8))

## [2.151.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.150.4...v2.151.0) (2026-12-19)


### Features

* **hermes_agent:** optional read-only Notion MCP client ([#3597](https://github.com/dryvist/ansible-proxmox-ai/issues/3597)) ([bdae391](https://github.com/dryvist/ansible-proxmox-ai/commit/bdae3913c7c6c3167d142a53df42e88afa8c17da))

## [2.150.4](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.150.3...v2.150.4) (2026-12-19)


### Bug Fixes

* **llm_router:** keep sandbox-only Qwen Cloud aliases out of shared rungs ([#3586](https://github.com/dryvist/ansible-proxmox-ai/issues/3586)) ([dd5d4c9](https://github.com/dryvist/ansible-proxmox-ai/commit/dd5d4c9777f3fa080ace30b5a2a8887b99be378f))

## [2.150.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.150.2...v2.150.3) (2026-12-19)


### Bug Fixes

* **hermes_agent:** let a profile replace the A2A platform hint ([#3583](https://github.com/dryvist/ansible-proxmox-ai/issues/3583)) ([2c69bc9](https://github.com/dryvist/ansible-proxmox-ai/commit/2c69bc96cc9420fd0b3d8be6d22b52f6102c8958))
* **hermes_agent:** name platform_hints in the locked-profile failure message ([#3591](https://github.com/dryvist/ansible-proxmox-ai/issues/3591)) ([fefc57a](https://github.com/dryvist/ansible-proxmox-ai/commit/fefc57a926a1936c7e19887c7687d376cbacb9d0))

## [2.150.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.150.1...v2.150.2) (2026-12-19)


### Bug Fixes

* **llm-router:** turn on Home Assistant's router key read ([#3584](https://github.com/dryvist/ansible-proxmox-ai/issues/3584)) ([bb70d89](https://github.com/dryvist/ansible-proxmox-ai/commit/bb70d896175da3186d154821cab793d5e507f372))

## [2.150.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.150.0...v2.150.1) (2026-12-19)


### Bug Fixes

* **hermes_agent:** pin nix-hermes v0.36.2 ([#3585](https://github.com/dryvist/ansible-proxmox-ai/issues/3585)) ([d774769](https://github.com/dryvist/ansible-proxmox-ai/commit/d77476972492d3ddd0c1cb3ab078eeb6fcd6f49f))
* **llm_router:** read the Home Assistant router key through the secret-path grammar ([#3577](https://github.com/dryvist/ansible-proxmox-ai/issues/3577)) ([432673e](https://github.com/dryvist/ansible-proxmox-ai/commit/432673e905855141716d9e7a910d4b16e339bcdf))

## [2.150.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.149.6...v2.150.0) (2026-12-19)


### Features

* **llm_router:** Qwen Cloud purpose aliases for sandbox coding ([#3549](https://github.com/dryvist/ansible-proxmox-ai/issues/3549)) ([582a256](https://github.com/dryvist/ansible-proxmox-ai/commit/582a256b53a128d34e83aaee5dbc0e5a3f7feba3))

## [2.149.6](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.149.5...v2.149.6) (2026-12-19)


### Bug Fixes

* **hermes_agent:** fetch the companion UI checkout in full ([#3573](https://github.com/dryvist/ansible-proxmox-ai/issues/3573)) ([ef29caf](https://github.com/dryvist/ansible-proxmox-ai/commit/ef29cafeaa7066a8400d1c4c9a0308776357145f))
* **hermes_agent:** pin nix-hermes v0.36.1 ([#3576](https://github.com/dryvist/ansible-proxmox-ai/issues/3576)) ([908b16e](https://github.com/dryvist/ansible-proxmox-ai/commit/908b16e808ac68abaafcebf7b71e9ac065085a7b))

## [2.149.5](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.149.4...v2.149.5) (2026-12-19)


### Bug Fixes

* **jinja:** write regex escapes and backreferences with one backslash ([#3571](https://github.com/dryvist/ansible-proxmox-ai/issues/3571)) ([2fc7ca8](https://github.com/dryvist/ansible-proxmox-ai/commit/2fc7ca884e220d9ff4dee6918d64795b19504680))

## [2.149.4](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.149.3...v2.149.4) (2026-12-19)


### Bug Fixes

* **llm_router:** give the per-member completion a budget that returns text ([#3568](https://github.com/dryvist/ansible-proxmox-ai/issues/3568)) ([f8c13af](https://github.com/dryvist/ansible-proxmox-ai/commit/f8c13af1058f5eff08564a4491c920670645a41d))

## [2.149.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.149.2...v2.149.3) (2026-12-19)


### Bug Fixes

* **hermes_agent:** read the Splunk channel from the identity domain view ([#3565](https://github.com/dryvist/ansible-proxmox-ai/issues/3565)) ([6c0851f](https://github.com/dryvist/ansible-proxmox-ai/commit/6c0851fb16e60190522a52bdda04c83b067f86af))

## [2.149.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.149.1...v2.149.2) (2026-12-19)


### Bug Fixes

* **hermes_agent:** end the default SOUL with the agent's roster name ([#3562](https://github.com/dryvist/ansible-proxmox-ai/issues/3562)) ([3bfced0](https://github.com/dryvist/ansible-proxmox-ai/commit/3bfced042067f96e502bc1212f41e87ef459b075))

## [2.149.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.149.0...v2.149.1) (2026-12-19)


### Bug Fixes

* **hermes_agent:** send only the final answer from the API server ([#3557](https://github.com/dryvist/ansible-proxmox-ai/issues/3557)) ([8a8ae3f](https://github.com/dryvist/ansible-proxmox-ai/commit/8a8ae3ff6faff9ad448947089570189087835e5e))
* **hermes_agent:** send the owner gateway header in the Splunk MCP probe ([#3556](https://github.com/dryvist/ansible-proxmox-ai/issues/3556)) ([f432054](https://github.com/dryvist/ansible-proxmox-ai/commit/f4320543c0c60fd3ff5065aa3e5bb6785e8917a3))

## [2.149.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.148.0...v2.149.0) (2026-12-19)


### Features

* **hermes:** install clerk-envelope-guard for youtrack-clerk ([#3551](https://github.com/dryvist/ansible-proxmox-ai/issues/3551)) ([03f8803](https://github.com/dryvist/ansible-proxmox-ai/commit/03f8803aa0483f16ce715a2e7b3256c4a65d9fbd))
* **llm_router:** verify each member's readiness, database and one completion ([#3555](https://github.com/dryvist/ansible-proxmox-ai/issues/3555)) ([ed4f321](https://github.com/dryvist/ansible-proxmox-ai/commit/ed4f32111e0ce134e652f0e90ea192c31307e727))

## [2.148.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.147.0...v2.148.0) (2026-12-19)


### Features

* **hermes_agent:** enable the YouTrack clerk plugins ([#3534](https://github.com/dryvist/ansible-proxmox-ai/issues/3534)) ([616d7a3](https://github.com/dryvist/ansible-proxmox-ai/commit/616d7a3b419d35fb531c58c649074b1e7163c421))
* **hermes_agent:** load YouTrack plugins for youtrack-clerk ([#3525](https://github.com/dryvist/ansible-proxmox-ai/issues/3525)) ([f504028](https://github.com/dryvist/ansible-proxmox-ai/commit/f50402899c54482789c5a9ff462e51faadac47bc))
* **hermes_agent:** per-profile context-file cap for youtrack-clerk ([#3524](https://github.com/dryvist/ansible-proxmox-ai/issues/3524)) ([0e51480](https://github.com/dryvist/ansible-proxmox-ai/commit/0e51480100b374b32e2ea1252758e2ca4465f40d))
* **hermes_agent:** raise A2A max ping-pong turns to 25 ([#3542](https://github.com/dryvist/ansible-proxmox-ai/issues/3542)) ([fa03e7b](https://github.com/dryvist/ansible-proxmox-ai/commit/fa03e7ba1c65d50a299dd20656df51c9e44378e8))
* **hermes_agent:** treat allowed Slack users' user-token posts as human messages ([#3541](https://github.com/dryvist/ansible-proxmox-ai/issues/3541)) ([2a637aa](https://github.com/dryvist/ansible-proxmox-ai/commit/2a637aabc9b0f35cdf52f21c4ae4a49527aaf360))
* **hermes:** enable youtrack-clerk bulk and closure plugins ([#3550](https://github.com/dryvist/ansible-proxmox-ai/issues/3550)) ([d7cf1e9](https://github.com/dryvist/ansible-proxmox-ai/commit/d7cf1e9aec59e8928081d6039fdebbb827181e27))


### Bug Fixes

* **fabric_watchdog:** run as the guest's own Hermes user ([#3538](https://github.com/dryvist/ansible-proxmox-ai/issues/3538)) ([2718f89](https://github.com/dryvist/ansible-proxmox-ai/commit/2718f894f6a8f1e32af9ec162eb033931c006e86))
* **hermes_agent:** advertise the gateway route as the A2A card url ([#3523](https://github.com/dryvist/ansible-proxmox-ai/issues/3523)) ([347d7d1](https://github.com/dryvist/ansible-proxmox-ai/commit/347d7d1969750a69d5de7bb348957c0510b3a845))
* **hermes_agent:** drop broken tools and quiet the credential canary ([#3543](https://github.com/dryvist/ansible-proxmox-ai/issues/3543)) ([6a97b42](https://github.com/dryvist/ansible-proxmox-ai/commit/6a97b42a6ca59f032d30467cfe0e6058e7e96e27))
* **hermes_agent:** keep Splunk work on the identity that owns Splunk ([#3527](https://github.com/dryvist/ansible-proxmox-ai/issues/3527)) ([a6788cd](https://github.com/dryvist/ansible-proxmox-ai/commit/a6788cd2b23ec159dd62f408b42618014fa6bc45))
* **hermes_agent:** keep the YouTrack clerk plugins off until their reads are granted ([#3536](https://github.com/dryvist/ansible-proxmox-ai/issues/3536)) ([fad2404](https://github.com/dryvist/ansible-proxmox-ai/commit/fad2404a606b956d294bf3a3b52f18119841c6e2))
* **hermes_agent:** owned MCP fields read from the owner's own view ([#3547](https://github.com/dryvist/ansible-proxmox-ai/issues/3547)) ([c2f43cd](https://github.com/dryvist/ansible-proxmox-ai/commit/c2f43cd5b361dc78405320b7bab174aa22f61a54))
* **hermes_agent:** place voice-learn on the style owner ([#3529](https://github.com/dryvist/ansible-proxmox-ai/issues/3529)) ([1f34cd2](https://github.com/dryvist/ansible-proxmox-ai/commit/1f34cd28621858ac74f461b527967bc28b5cee75))
* **hermes_agent:** post scheduled job output top-level in its channel ([#3546](https://github.com/dryvist/ansible-proxmox-ai/issues/3546)) ([37732e3](https://github.com/dryvist/ansible-proxmox-ai/commit/37732e3e827d5e714c9e185f733233378a134abf))
* **hermes_agent:** read a shared-view identity's router key from its own view ([#3526](https://github.com/dryvist/ansible-proxmox-ai/issues/3526)) ([7e61213](https://github.com/dryvist/ansible-proxmox-ai/commit/7e612131d8a95081070213264d2f6af2f5d1ef2b))
* **hermes_agent:** repeat a cron failure alert at most once a day ([#3544](https://github.com/dryvist/ansible-proxmox-ai/issues/3544)) ([65196f6](https://github.com/dryvist/ansible-proxmox-ai/commit/65196f6099268a6102fd8793211dcd0ed6bc4df5))
* **hermes_agent:** run the gateway through the proxy on every proxy-only guest ([#3539](https://github.com/dryvist/ansible-proxmox-ai/issues/3539)) ([a1466d1](https://github.com/dryvist/ansible-proxmox-ai/commit/a1466d13f692a1d5d3c6b2feda0fa673e2fad0a7))
* **hermes_agent:** treat a Hermes guest without the direct-egress tag as proxy-only ([#3540](https://github.com/dryvist/ansible-proxmox-ai/issues/3540)) ([dafb097](https://github.com/dryvist/ansible-proxmox-ai/commit/dafb0973c2278617800476fb8af27bc9b3905aa2))
* **hermes:** check and create the memory bank through the direct tenant API ([#3531](https://github.com/dryvist/ansible-proxmox-ai/issues/3531)) ([0faa09e](https://github.com/dryvist/ansible-proxmox-ai/commit/0faa09e471e6af46e72234ffe9d833d66f8a341a))
* **hermes:** place each operating profile on the identity that owns its system ([#3533](https://github.com/dryvist/ansible-proxmox-ai/issues/3533)) ([2593a2d](https://github.com/dryvist/ansible-proxmox-ai/commit/2593a2da0cd5716a11b51997da69d26fd9258397))
* **hermes:** require the Kanban orchestrator profile only on the default job identities ([#3535](https://github.com/dryvist/ansible-proxmox-ai/issues/3535)) ([3a815ff](https://github.com/dryvist/ansible-proxmox-ai/commit/3a815ff547163fe39015ffdc577a8d7256e69f5c))
* **hermes:** treat a profile bank equal to the agent bank as the agent bank ([#3532](https://github.com/dryvist/ansible-proxmox-ai/issues/3532)) ([2748f54](https://github.com/dryvist/ansible-proxmox-ai/commit/2748f54542ffa34bd260d4df346434e1364b91d6))
* **llm_router:** drop OpenCode Go ids the provider no longer lists ([#3545](https://github.com/dryvist/ansible-proxmox-ai/issues/3545)) ([911492a](https://github.com/dryvist/ansible-proxmox-ai/commit/911492a9a63d31a414a86177285c6567f4bc6404))
* **llm_router:** pin litellm 1.114.1 ([#3548](https://github.com/dryvist/ansible-proxmox-ai/issues/3548)) ([87eae83](https://github.com/dryvist/ansible-proxmox-ai/commit/87eae83f2ce86898f6e6808cdf773f59f7049a75))
* **squid:** let non-isolated Hermes guests on the proxy reach Slack and the gate page ([#3537](https://github.com/dryvist/ansible-proxmox-ai/issues/3537)) ([8c224c6](https://github.com/dryvist/ansible-proxmox-ai/commit/8c224c6007db8c3a74108a69aad2d0be7184365f))

## [2.147.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.146.1...v2.147.0) (2026-12-14)


### Features

* **hermes_agent:** pick the content bundle from the owned system ([#3516](https://github.com/dryvist/ansible-proxmox-ai/issues/3516)) ([b8ce2f8](https://github.com/dryvist/ansible-proxmox-ai/commit/b8ce2f837f90d5332a176d6dbaec26603afa9826))


### Bug Fixes

* **llm_router:** match GPU deployment parallelism to the model server's slots ([#3517](https://github.com/dryvist/ansible-proxmox-ai/issues/3517)) ([c3e4da0](https://github.com/dryvist/ansible-proxmox-ai/commit/c3e4da058f17e245ba8c30f2896296da533c02fb))
* tune YouTrack clerk request limits and memory behavior ([#3514](https://github.com/dryvist/ansible-proxmox-ai/issues/3514)) ([2d6de57](https://github.com/dryvist/ansible-proxmox-ai/commit/2d6de5794044e19855d6b72ea629dff481419317))

## [2.146.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.146.0...v2.146.1) (2026-12-14)


### Bug Fixes

* **hermes_agent:** build the dashboard with the Hermes-managed Node runtime ([#3515](https://github.com/dryvist/ansible-proxmox-ai/issues/3515)) ([77eab58](https://github.com/dryvist/ansible-proxmox-ai/commit/77eab5879f71c0f7bdb425dcb5e78f940309f9bf))
* **hermes_agent:** route every Hermes guest's runtime install through the proxy ([#3511](https://github.com/dryvist/ansible-proxmox-ai/issues/3511)) ([71179c5](https://github.com/dryvist/ansible-proxmox-ai/commit/71179c5c17304b558dd0984778e00d86591c7fee))

## [2.146.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.145.1...v2.146.0) (2026-12-14)


### Features

* **hermes-agent:** ship agent and A2A audit logs ([#3503](https://github.com/dryvist/ansible-proxmox-ai/issues/3503)) ([68570d0](https://github.com/dryvist/ansible-proxmox-ai/commit/68570d03d3964316a9c96f5af482944f49254b5d))
* **llm_gpu_serving:** reversible switch-off of the Ming TTS co-resident route on the embed guest ([#3494](https://github.com/dryvist/ansible-proxmox-ai/issues/3494)) ([0777832](https://github.com/dryvist/ansible-proxmox-ai/commit/07778322a8621bd83263a33666ba97cafe8c2607))
* **searxng-docker:** finish the role to the crawl4ai pattern ([#3495](https://github.com/dryvist/ansible-proxmox-ai/issues/3495)) ([6ca906e](https://github.com/dryvist/ansible-proxmox-ai/commit/6ca906efb491866c6e4fc3a31a658749633e1e64))

## [2.145.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.145.0...v2.145.1) (2026-12-14)


### Bug Fixes

* **agentgateway:** point the Homebox MCP tools at the entities API ([#3508](https://github.com/dryvist/ansible-proxmox-ai/issues/3508)) ([0fa5db6](https://github.com/dryvist/ansible-proxmox-ai/commit/0fa5db6ab8fa2cdd964e2def1e21df3afcec9da7))

## [2.145.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.144.0...v2.145.0) (2026-12-14)


### Features

* **agentgateway:** add a read-only Homebox MCP route ([#3505](https://github.com/dryvist/ansible-proxmox-ai/issues/3505)) ([95edd06](https://github.com/dryvist/ansible-proxmox-ai/commit/95edd06cff2a36c438020966871a01c31850669f))

## [2.144.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.143.3...v2.144.0) (2026-12-14)


### Features

* **searxng-docker:** finish the role to the crawl4ai pattern ([#3500](https://github.com/dryvist/ansible-proxmox-ai/issues/3500)) ([b56fba2](https://github.com/dryvist/ansible-proxmox-ai/commit/b56fba222741b2f40ce1a149d9143a78fee254b2))

## [2.143.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.143.2...v2.143.3) (2026-12-14)


### Bug Fixes

* **hermes_agent:** check the roster home mount with mountpoint ([#3497](https://github.com/dryvist/ansible-proxmox-ai/issues/3497)) ([28d3f4f](https://github.com/dryvist/ansible-proxmox-ai/commit/28d3f4fa95953bb7e398930369392b842dd28880))

## [2.143.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.143.1...v2.143.2) (2026-12-14)


### Bug Fixes

* **openbao-secrets:** gate the jarvis app read until its grant is applied ([#3491](https://github.com/dryvist/ansible-proxmox-ai/issues/3491)) ([cf8aab6](https://github.com/dryvist/ansible-proxmox-ai/commit/cf8aab6eee93105135926197a4a28f51c6963f42))

## [2.143.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.143.0...v2.143.1) (2026-12-13)


### Bug Fixes

* **llm_router:** keep the Semaphore converge agent key switched off ([#3488](https://github.com/dryvist/ansible-proxmox-ai/issues/3488)) ([49dc2f5](https://github.com/dryvist/ansible-proxmox-ai/commit/49dc2f51691f1d253e55ab426269283e14f545a2))

## [2.143.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.142.0...v2.143.0) (2026-12-13)


### Features

* **hermes:** add the jarvis agent entries alongside donna ([#3485](https://github.com/dryvist/ansible-proxmox-ai/issues/3485)) ([ede336b](https://github.com/dryvist/ansible-proxmox-ai/commit/ede336b37959193958e85b64a5012a4090919f63))

## [2.142.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.141.0...v2.142.0) (2026-12-13)


### Features

* **inventory:** register the Jarvis Hermes identity ([#3482](https://github.com/dryvist/ansible-proxmox-ai/issues/3482)) ([85be5cf](https://github.com/dryvist/ansible-proxmox-ai/commit/85be5cffd2507c165c877323c76a6893336fff44))

## [2.141.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.140.0...v2.141.0) (2026-12-13)


### Features

* **agent:** opencode-qwen run j-45d82aff2dab48ee ([0d221e7](https://github.com/dryvist/ansible-proxmox-ai/commit/0d221e7b7e2988291594695dbb94bdcc5cde34ca))

## [2.140.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.139.2...v2.140.0) (2026-12-13)


### Features

* **llm_router:** give the claude-code key the Semaphore converge agent ([#3428](https://github.com/dryvist/ansible-proxmox-ai/issues/3428)) ([76a1e33](https://github.com/dryvist/ansible-proxmox-ai/commit/76a1e336b60a87c1ecfd5ac3275c21b66328d9a7))

## [2.139.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.139.1...v2.139.2) (2026-12-13)


### Bug Fixes

* **hermes_agent:** remove stored Nous identities with Hermes' own logout and guest cleanup ([#3446](https://github.com/dryvist/ansible-proxmox-ai/issues/3446)) ([9051b7e](https://github.com/dryvist/ansible-proxmox-ai/commit/9051b7ee617edd3405225d36c6f48022f873af7e))

## [2.139.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.139.0...v2.139.1) (2026-12-12)


### Bug Fixes

* **llm_router:** pin prisma 0.11.0 for LiteLLM 1.112.2 ([#3472](https://github.com/dryvist/ansible-proxmox-ai/issues/3472)) ([18a467b](https://github.com/dryvist/ansible-proxmox-ai/commit/18a467b141058105e20847fa6b7e580166e9f618))

## [2.139.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.138.1...v2.139.0) (2026-12-12)


### Features

* **openbao_secrets:** read the YouTrack clerk keys from the int leaf ([#3435](https://github.com/dryvist/ansible-proxmox-ai/issues/3435)) ([82a3f37](https://github.com/dryvist/ansible-proxmox-ai/commit/82a3f373ba77a88488fffb80cc6214c022db81bd))

## [2.138.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.138.0...v2.138.1) (2026-12-12)


### Bug Fixes

* **hermes_agent:** stop passing the runtime uv back from the agent uv ([#3459](https://github.com/dryvist/ansible-proxmox-ai/issues/3459)) ([064f8b8](https://github.com/dryvist/ansible-proxmox-ai/commit/064f8b8848aa9978b1cfe74160a2142b28ff3b02))

## [2.138.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.137.3...v2.138.0) (2026-12-12)


### Features

* **agentgateway_docker:** accept the caller key as a bearer token on A2A routes ([#3450](https://github.com/dryvist/ansible-proxmox-ai/issues/3450)) ([4e624c3](https://github.com/dryvist/ansible-proxmox-ai/commit/4e624c308c4108cee551d9365c11b9b1d9e1a39d))

## [2.137.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.137.2...v2.137.3) (2026-12-12)


### Bug Fixes

* **agentgateway_docker:** name Dify agent targets dify-&lt;app&gt; so they never collide with built-in servers ([#3434](https://github.com/dryvist/ansible-proxmox-ai/issues/3434)) ([5a87926](https://github.com/dryvist/ansible-proxmox-ai/commit/5a87926bcd3d47b5e66a1e81ec3ac6fbb3232811))
* **hermes_agent:** give agent-created cron jobs the profile failure target ([#3432](https://github.com/dryvist/ansible-proxmox-ai/issues/3432)) ([0e55c23](https://github.com/dryvist/ansible-proxmox-ai/commit/0e55c23009d3336190a321d3433c3cf97cb21005))
* **hermes_agent:** name and trust the gateway as the inbound A2A peer ([7e43e42](https://github.com/dryvist/ansible-proxmox-ai/commit/7e43e422ca918ebeb891c3adac887c98fad7ad3f))
* **hermes_agent:** trust gateway-forwarded A2A requests by named peer token ([#3449](https://github.com/dryvist/ansible-proxmox-ai/issues/3449)) ([7e43e42](https://github.com/dryvist/ansible-proxmox-ai/commit/7e43e422ca918ebeb891c3adac887c98fad7ad3f))

## [2.137.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.137.1...v2.137.2) (2026-12-12)


### Bug Fixes

* **hermes_agent:** allow the a2a block on locked profiles ([#3444](https://github.com/dryvist/ansible-proxmox-ai/issues/3444)) ([7a94672](https://github.com/dryvist/ansible-proxmox-ai/commit/7a9467237a583646311be9a790aa44b4a2612804))
* **hermes_agent:** cap the cron envelope status in its warning line ([#3441](https://github.com/dryvist/ansible-proxmox-ai/issues/3441)) ([6270c25](https://github.com/dryvist/ansible-proxmox-ai/commit/6270c25b8e9444dfda7fa59c38508ea9964822aa))
* **llm_router:** keep Crawl4AI off locked profile keys ([#3442](https://github.com/dryvist/ansible-proxmox-ai/issues/3442)) ([9c1df2b](https://github.com/dryvist/ansible-proxmox-ai/commit/9c1df2bb2b975e75abe8b7f15a47515f48882b48))

## [2.137.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.137.0...v2.137.1) (2026-12-12)


### Bug Fixes

* **hermes_agent:** turn the Nous guest off from one shared config include ([#3427](https://github.com/dryvist/ansible-proxmox-ai/issues/3427)) ([af00b75](https://github.com/dryvist/ansible-proxmox-ai/commit/af00b757a7266f179ee26282d75af4fd42c31fc8))

## [2.137.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.136.0...v2.137.0) (2026-12-12)


### Features

* **hermes_agent:** match profile prompts to catalog files by manifest agent name ([#3438](https://github.com/dryvist/ansible-proxmox-ai/issues/3438)) ([ac0065c](https://github.com/dryvist/ansible-proxmox-ai/commit/ac0065ce57244787ac06617b5d063fefccea2d95))

## [2.136.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.135.0...v2.136.0) (2026-12-12)


### Features

* serve YouTrack clerk over A2A with issue writes ([#3429](https://github.com/dryvist/ansible-proxmox-ai/issues/3429)) ([e5eb15d](https://github.com/dryvist/ansible-proxmox-ai/commit/e5eb15d9f6adff7dc8d8ec6bc62f7778e502c0da))


### Bug Fixes

* **hermes_agent:** deny the remote connector toolset on every profile ([#3426](https://github.com/dryvist/ansible-proxmox-ai/issues/3426)) ([4ba1024](https://github.com/dryvist/ansible-proxmox-ai/commit/4ba1024659e5c42785b802957746269f39f87d1a))
* **hermes_agent:** never deliver a cron JSON envelope to chat ([#3430](https://github.com/dryvist/ansible-proxmox-ai/issues/3430)) ([fec2ae6](https://github.com/dryvist/ansible-proxmox-ai/commit/fec2ae627b7f1a7c4339ee8f854b79707e34ec62))

## [2.135.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.134.0...v2.135.0) (2026-12-11)


### Features

* **hermes_agent:** run ai-news every 15 minutes ([#3424](https://github.com/dryvist/ansible-proxmox-ai/issues/3424)) ([73d465a](https://github.com/dryvist/ansible-proxmox-ai/commit/73d465a089d6c06b54ee97c681f37b757e6cad4a))

## [2.134.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.133.1...v2.134.0) (2026-12-11)


### Features

* **llm_router:** keep Vikunja and Zammad MCP servers on their app agents ([#3418](https://github.com/dryvist/ansible-proxmox-ai/issues/3418)) ([2289050](https://github.com/dryvist/ansible-proxmox-ai/commit/2289050d623a5c6c2a00f378a792d88cb57ad0a4))
* **prompt_guard_docker:** serve Prompt Guard 2 on Text Embeddings Inference, disabled by default ([#3420](https://github.com/dryvist/ansible-proxmox-ai/issues/3420)) ([58b6e12](https://github.com/dryvist/ansible-proxmox-ai/commit/58b6e12a9a747eca9d6dc11f5b594db7464c5885))
* **searxng_docker:** add the SearXNG web search role, disabled by default ([#3419](https://github.com/dryvist/ansible-proxmox-ai/issues/3419)) ([d5bf7b9](https://github.com/dryvist/ansible-proxmox-ai/commit/d5bf7b939355b020bfbf978df5212b22fd9ebf46))


### Bug Fixes

* declare the repository skill groups once ([#3415](https://github.com/dryvist/ansible-proxmox-ai/issues/3415)) ([cd34009](https://github.com/dryvist/ansible-proxmox-ai/commit/cd34009cf930cdd89cca66f357000392d38b6565))
* **hermes_agent:** keep JSON out of cron rollup cause labels ([#3422](https://github.com/dryvist/ansible-proxmox-ai/issues/3422)) ([724ed4a](https://github.com/dryvist/ansible-proxmox-ai/commit/724ed4a5d80d671ccfbd06e3de508b86c21f2470))
* **llm_router:** persist drift findings under the items key ([#3416](https://github.com/dryvist/ansible-proxmox-ai/issues/3416)) ([0b6e241](https://github.com/dryvist/ansible-proxmox-ai/commit/0b6e241caae245c53e179b541df9b737698bbddc))
* **llm_router:** raise the local-only Hermes key rate limit to a role default ([#3417](https://github.com/dryvist/ansible-proxmox-ai/issues/3417)) ([ef05fe2](https://github.com/dryvist/ansible-proxmox-ai/commit/ef05fe296102ed29fb3e637c77467fe39b8bf676))
* **llm_router:** raise the local-only Hermes key rate limit to a role default of 600 per minute ([ef05fe2](https://github.com/dryvist/ansible-proxmox-ai/commit/ef05fe296102ed29fb3e637c77467fe39b8bf676))
* retain a single skill group declaration ([cd34009](https://github.com/dryvist/ansible-proxmox-ai/commit/cd34009cf930cdd89cca66f357000392d38b6565))

## [2.133.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.133.0...v2.133.1) (2026-12-09)


### Bug Fixes

* **llm_router:** disable two models the OpenCode Go listing no longer offers ([#3412](https://github.com/dryvist/ansible-proxmox-ai/issues/3412)) ([3ded943](https://github.com/dryvist/ansible-proxmox-ai/commit/3ded943d8089d6c64acba2884273f3ee8ca38ae7))

## [2.133.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.132.0...v2.133.0) (2026-12-09)


### Features

* **agentgateway:** one MCP catalog, and Claude Duet on every server by default ([#3281](https://github.com/dryvist/ansible-proxmox-ai/issues/3281)) ([3bed580](https://github.com/dryvist/ansible-proxmox-ai/commit/3bed5808f92d73acf6f2277f3832d00840023128))
* **hermes_agent:** let agents start Slack posts and threads, not only reply ([#3409](https://github.com/dryvist/ansible-proxmox-ai/issues/3409)) ([0ae9aad](https://github.com/dryvist/ansible-proxmox-ai/commit/0ae9aad418eed04807d83c69a3c3ae10f16e1b24))


### Bug Fixes

* **llm_router:** register serving gate ids as disabled ([#3408](https://github.com/dryvist/ansible-proxmox-ai/issues/3408)) ([4eb62d7](https://github.com/dryvist/ansible-proxmox-ai/commit/4eb62d7d6b9e8ee5c8599c7e7e35d4f8e6cbca21))

## [2.132.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.131.0...v2.132.0) (2026-12-09)


### Features

* **hermes_agent:** self-audit, operator-waits and nightly simplify runs for every agent ([#3383](https://github.com/dryvist/ansible-proxmox-ai/issues/3383)) ([7c404a5](https://github.com/dryvist/ansible-proxmox-ai/commit/7c404a5f2b34a3f198b71994166815018a649e49))

## [2.131.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.130.0...v2.131.0) (2026-12-09)


### Features

* **llm_router:** grant Donna's key the YouTrack clerk model ([d27ed85](https://github.com/dryvist/ansible-proxmox-ai/commit/d27ed85b79508a631793930534aa8d50bc4195cd))
* **llm_router:** let the donna key call the YouTrack clerk ([#3373](https://github.com/dryvist/ansible-proxmox-ai/issues/3373)) ([d27ed85](https://github.com/dryvist/ansible-proxmox-ai/commit/d27ed85b79508a631793930534aa8d50bc4195cd))

## [2.130.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.129.0...v2.130.0) (2026-12-09)


### Features

* **llm_router:** add the freellmapi free-tier gateway tier ([#3397](https://github.com/dryvist/ansible-proxmox-ai/issues/3397)) ([efca159](https://github.com/dryvist/ansible-proxmox-ai/commit/efca15966ee5f0c06b3ca2f334ce78d241772cac))

## [2.129.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.128.0...v2.129.0) (2026-12-09)


### Features

* **freellmapi_docker:** run freellmapi behind a Gluetun VPN tunnel ([#3393](https://github.com/dryvist/ansible-proxmox-ai/issues/3393)) ([aefd4de](https://github.com/dryvist/ansible-proxmox-ai/commit/aefd4dedb934e2c84eb3867e9c9fe051e4466b4c))

## [2.128.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.127.0...v2.128.0) (2026-12-09)


### Features

* **hermes_agent:** add a daily reflection post to the community channel ([#3388](https://github.com/dryvist/ansible-proxmox-ai/issues/3388)) ([6405b18](https://github.com/dryvist/ansible-proxmox-ai/commit/6405b18dc2f0c367f71bbc8361d966cca22256a3))

## [2.127.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.126.0...v2.127.0) (2026-12-09)


### Features

* **hermes_agent:** schedule the nightly Slack noise review ([#3394](https://github.com/dryvist/ansible-proxmox-ai/issues/3394)) ([813ba0e](https://github.com/dryvist/ansible-proxmox-ai/commit/813ba0eb56c319177c7bf6cbb6bf7be4fa9d7a18))

## [2.126.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.125.0...v2.126.0) (2026-12-09)


### Features

* **agent:** autonomous zcode run j-6e4b372205d9570a ([#2498](https://github.com/dryvist/ansible-proxmox-ai/issues/2498)) ([3d39715](https://github.com/dryvist/ansible-proxmox-ai/commit/3d39715e1f7cacd4752a18adc610c1557d5f006c))
* **agent:** opencode-qwen run j-4d00c8d5be194a1d ([f45a26f](https://github.com/dryvist/ansible-proxmox-ai/commit/f45a26f4e9764f85d07ac85edf5a32775d9d970a))
* **agent:** opencode-qwen run j-9fd760bbec73cedc ([bbbd95d](https://github.com/dryvist/ansible-proxmox-ai/commit/bbbd95d85107bb87638496e422459ff1bd4cdc0c))
* **agent:** record job changes ([#3290](https://github.com/dryvist/ansible-proxmox-ai/issues/3290)) ([bbbd95d](https://github.com/dryvist/ansible-proxmox-ai/commit/bbbd95d85107bb87638496e422459ff1bd4cdc0c))
* **agent:** zcode run j-2ca9b349b6db5fc5 ([b88b9d0](https://github.com/dryvist/ansible-proxmox-ai/commit/b88b9d0c1e880e6fc384f642f564a4c58b2edc4d))
* **agent:** zcode run j-b5669ed60a6e3a65 ([e9f8e24](https://github.com/dryvist/ansible-proxmox-ai/commit/e9f8e24b1640d5fffe0257149407f840e7c240b9))
* **agent:** zcode run j-eb39799e3fc70d55 ([b2dae10](https://github.com/dryvist/ansible-proxmox-ai/commit/b2dae10f59dfe8618d92234682c3dad8c7d0fb28))
* **benchmark-run:** add gbench runner suites ([#2796](https://github.com/dryvist/ansible-proxmox-ai/issues/2796)) ([c31bb49](https://github.com/dryvist/ansible-proxmox-ai/commit/c31bb490742269643dbec62e54c6a67d8fdb80a7))
* **benchmark-run:** add optional gbench text-only and stress controls ([#2825](https://github.com/dryvist/ansible-proxmox-ai/issues/2825)) ([edc70f8](https://github.com/dryvist/ansible-proxmox-ai/commit/edc70f8ae2802b25b34f65523c348eb5b168535b))
* **campaign:** support gbench recipes in llm-model-campaign ([#2793](https://github.com/dryvist/ansible-proxmox-ai/issues/2793)) ([7bc7b2c](https://github.com/dryvist/ansible-proxmox-ai/commit/7bc7b2c0d9beab114a4d427646e35574a9d7407b))
* **dify_docker:** check free space before pulling images ([#2755](https://github.com/dryvist/ansible-proxmox-ai/issues/2755)) ([23ed3ff](https://github.com/dryvist/ansible-proxmox-ai/commit/23ed3ffc11bbb610c291bdaa738e9199c5a28dbd))
* **hermes_agent:** add opt-in cron doctor and soul edit drill tags ([#3078](https://github.com/dryvist/ansible-proxmox-ai/issues/3078)) ([5e86856](https://github.com/dryvist/ansible-proxmox-ai/commit/5e868565b54d3c327b1576c4d04d344d950741de))
* **hermes_agent:** add the shared agent hierarchy to every unlocked profile ([#3390](https://github.com/dryvist/ansible-proxmox-ai/issues/3390)) ([40a83d2](https://github.com/dryvist/ansible-proxmox-ai/commit/40a83d2be345a5f444cb83dca282d09ee59e2da0))
* **hermes_agent:** add the zammad-ops incident agent profile ([#3363](https://github.com/dryvist/ansible-proxmox-ai/issues/3363)) ([e42b703](https://github.com/dryvist/ansible-proxmox-ai/commit/e42b7037c96119849e7f965f7c542b2f829e5bc8))
* **hermes_agent:** add Vikunja backlog review and session follow-up crons ([#2862](https://github.com/dryvist/ansible-proxmox-ai/issues/2862)) ([c8bac2d](https://github.com/dryvist/ansible-proxmox-ai/commit/c8bac2dd53824feaf5829e8995cc3c86bfabe82c))
* **hermes_agent:** answer bots and untagged messages in agent channels ([#3346](https://github.com/dryvist/ansible-proxmox-ai/issues/3346)) ([1130fbf](https://github.com/dryvist/ansible-proxmox-ai/commit/1130fbffb2de27771eeb1e54eea0afd14bea791a))
* **hermes_agent:** answer untagged in every channel named for the agent ([#3386](https://github.com/dryvist/ansible-proxmox-ai/issues/3386)) ([ec5128f](https://github.com/dryvist/ansible-proxmox-ai/commit/ec5128f859195d0413e5dffedf1b28234cea8083))
* **hermes_agent:** answer untagged messages in an own-app agent home channel ([#3354](https://github.com/dryvist/ansible-proxmox-ai/issues/3354)) ([5373dd9](https://github.com/dryvist/ansible-proxmox-ai/commit/5373dd91cab0e3fd2ec470336b5a1883b375f26a))
* **hermes_agent:** archive inherited Pepper profile homes on request ([#3293](https://github.com/dryvist/ansible-proxmox-ai/issues/3293)) ([5efbcae](https://github.com/dryvist/ansible-proxmox-ai/commit/5efbcae5018a8b9f77bdc095cdce3a2ccf8b8359))
* **hermes_agent:** cap clerk profiles at 36 agent turns ([#3105](https://github.com/dryvist/ansible-proxmox-ai/issues/3105)) ([723d65a](https://github.com/dryvist/ansible-proxmox-ai/commit/723d65aea62c977bc76f70ecfd5129ec477215b5))
* **hermes_agent:** declare one tracker clerk profile per calling role and the triage, nightly and windows profiles ([#3004](https://github.com/dryvist/ansible-proxmox-ai/issues/3004)) ([a3a5c38](https://github.com/dryvist/ansible-proxmox-ai/commit/a3a5c38dcc4785ed3fefdcf47f62788f8aa0c8fe))
* **hermes_agent:** declare the three tracker agent schedules with catalog prompts at an hourly watch cadence ([#3005](https://github.com/dryvist/ansible-proxmox-ai/issues/3005)) ([3ba9b0f](https://github.com/dryvist/ansible-proxmox-ai/commit/3ba9b0f08b6fbbcb905dfa4b6625f74225ce4906))
* **hermes_agent:** deploy only the selected profiles with hermes_agent_profile_select ([#3107](https://github.com/dryvist/ansible-proxmox-ai/issues/3107)) ([5b3996a](https://github.com/dryvist/ansible-proxmox-ai/commit/5b3996a1685cefc1289d26d9e25686c00a204e3e))
* **hermes_agent:** derive Langfuse project keys from the agent roster ([#3285](https://github.com/dryvist/ansible-proxmox-ai/issues/3285)) ([2d1a0a2](https://github.com/dryvist/ansible-proxmox-ai/commit/2d1a0a22c4a9e0dd5951df5ec0fff4a831b45458))
* **hermes_agent:** Donna reads her Slack config leaf like Pepper ([#3379](https://github.com/dryvist/ansible-proxmox-ai/issues/3379)) ([ad6cb37](https://github.com/dryvist/ansible-proxmox-ai/commit/ad6cb37fab104b8cf01164a5c54ebb45822be52c))
* **hermes_agent:** five scheduled runs for the Zammad incident agent ([#3374](https://github.com/dryvist/ansible-proxmox-ai/issues/3374)) ([d10e9f6](https://github.com/dryvist/ansible-proxmox-ai/commit/d10e9f6cad4cab1c5ae1bcb36905120f289ba867))
* **hermes_agent:** gate later converge waves on earlier wave proof ([#3239](https://github.com/dryvist/ansible-proxmox-ai/issues/3239)) ([a329348](https://github.com/dryvist/ansible-proxmox-ai/commit/a329348f8dfb1933d7464cbb59ad0e1da28a0b95))
* **hermes_agent:** give Donna, Pepper and the Vikunja agent five daily runs ([#3352](https://github.com/dryvist/ansible-proxmox-ai/issues/3352)) ([f3c5db5](https://github.com/dryvist/ansible-proxmox-ai/commit/f3c5db53901124a32166e52e7708ba1348b8f769))
* **hermes_agent:** give locked tracker clerks their own memory banks ([#2930](https://github.com/dryvist/ansible-proxmox-ai/issues/2930)) ([6a9ff4e](https://github.com/dryvist/ansible-proxmox-ai/commit/6a9ff4e6d67957ea691ea3995d7aa2067b2f3fae))
* **hermes_agent:** give the trusted tracker profiles their memory banks ([#3009](https://github.com/dryvist/ansible-proxmox-ai/issues/3009)) ([b55cd37](https://github.com/dryvist/ansible-proxmox-ai/commit/b55cd3787aa9471f1215baf467815abff25851f9))
* **hermes_agent:** Hindsight is every agent's memory; local memory off ([#3382](https://github.com/dryvist/ansible-proxmox-ai/issues/3382)) ([de0f22f](https://github.com/dryvist/ansible-proxmox-ai/commit/de0f22f8e4ac1667408e7aa3ff5174903d23f29c))
* **hermes_agent:** keep dashboard SOUL.md edits and print their diff ([#3073](https://github.com/dryvist/ansible-proxmox-ai/issues/3073)) ([a306001](https://github.com/dryvist/ansible-proxmox-ai/commit/a30600158804f0bc27fc400faafc2ed83f0669fd))
* **hermes_agent:** locked clerk profiles published as router agent models ([#2830](https://github.com/dryvist/ansible-proxmox-ai/issues/2830)) ([13507f8](https://github.com/dryvist/ansible-proxmox-ai/commit/13507f86076ddc81968632df4997107f079b45bc))
* **hermes_agent:** prune stored sessions after 90 days ([#2904](https://github.com/dryvist/ansible-proxmox-ai/issues/2904)) ([144a66f](https://github.com/dryvist/ansible-proxmox-ai/commit/144a66fdcb4c0b6a9ee62c5ed287cdd635c06fdb))
* **hermes_agent:** read back the base text and memory switches in the verification gate ([#3016](https://github.com/dryvist/ansible-proxmox-ai/issues/3016)) ([b601894](https://github.com/dryvist/ansible-proxmox-ai/commit/b6018941f97686b83145b4552a316317b68bcddc))
* **hermes_agent:** read each identity's generated job API key ([#3276](https://github.com/dryvist/ansible-proxmox-ai/issues/3276)) ([6d60d53](https://github.com/dryvist/ansible-proxmox-ai/commit/6d60d5318497cb072350b28ef0d54dc088871ba6))
* **hermes_agent:** read Pepper's secrets from leaves named by service ([#3091](https://github.com/dryvist/ansible-proxmox-ai/issues/3091)) ([5a4eb21](https://github.com/dryvist/ansible-proxmox-ai/commit/5a4eb21000885957a0fecc2d0d5512c55869b9f1))
* **hermes_agent:** read tracker clerk souls from the pinned prompt pack ([#2941](https://github.com/dryvist/ansible-proxmox-ai/issues/2941)) ([871570f](https://github.com/dryvist/ansible-proxmox-ai/commit/871570f2bfbd4bfd78c5a6cbf12385014a8d7d16))
* **hermes_agent:** record the isolated router key sources as booleans (3340) ([925aee8](https://github.com/dryvist/ansible-proxmox-ai/commit/925aee8f5e867e0d692651d11d5c3f9ad78196f7))
* **hermes_agent:** render shared learning defaults for every unlocked profile ([#3385](https://github.com/dryvist/ansible-proxmox-ai/issues/3385)) ([8fce7f4](https://github.com/dryvist/ansible-proxmox-ai/commit/8fce7f4626b5c400a2a1cdd2bf03fe35a23c4e9e))
* **hermes_agent:** render Slack free-response channels from the config leaf (3338) ([6b47bc6](https://github.com/dryvist/ansible-proxmox-ai/commit/6b47bc6cbb6d594bc02fc2520884f122665e5d3c))
* **hermes_agent:** report the gateway startup timeline after verification ([#3241](https://github.com/dryvist/ansible-proxmox-ai/issues/3241)) ([462c2f5](https://github.com/dryvist/ansible-proxmox-ai/commit/462c2f59cfe6eefd71bdbd90cdb6631c2759bdd7))
* **hermes_agent:** run a daily stale-work digest on the orchestrator profile ([#2881](https://github.com/dryvist/ansible-proxmox-ai/issues/2881)) ([a6d2ab7](https://github.com/dryvist/ansible-proxmox-ai/commit/a6d2ab7b8d6ae5bbcfdf9ee83f8b30724003b798))
* **hermes_agent:** run the light crons on the small lane ([#2873](https://github.com/dryvist/ansible-proxmox-ai/issues/2873)) ([f513f66](https://github.com/dryvist/ansible-proxmox-ai/commit/f513f66f042c36d872ff601e7f8d09708d5fbaf2))
* **hermes_agent:** run the Vikunja tracker jobs on the vikunja-pm profile ([#3364](https://github.com/dryvist/ansible-proxmox-ai/issues/3364)) ([10f1d11](https://github.com/dryvist/ansible-proxmox-ai/commit/10f1d112b60efee2c821fcf9770b558744d92a5d))
* **hermes_agent:** run Vikunja MCP as the identity's own user when it has a token ([#3357](https://github.com/dryvist/ansible-proxmox-ai/issues/3357)) ([b141070](https://github.com/dryvist/ansible-proxmox-ai/commit/b14107089e02653b8ab55158dcc974d4e82683df))
* **hermes_agent:** schedule Pepper's release watch on the status channel (3339) ([b69035d](https://github.com/dryvist/ansible-proxmox-ai/commit/b69035d721d595bf151b70ea5d841997b52cfbcf))
* **hermes_agent:** schedule Pepper's weekly scouting report ([bedca2d](https://github.com/dryvist/ansible-proxmox-ai/commit/bedca2d9bf8bd72c13d3a184ad575b45916e6ca5))
* **hermes_agent:** schedule the hourly PR shepherd sweep ([#3314](https://github.com/dryvist/ansible-proxmox-ai/issues/3314)) ([ab7692d](https://github.com/dryvist/ansible-proxmox-ai/commit/ab7692d7f894be8441fd1306e9ada184be8dcb50))
* **hermes_agent:** set a conventions-only retain rule and a two-tool list on each tracker bank ([#2980](https://github.com/dryvist/ansible-proxmox-ai/issues/2980)) ([53225b2](https://github.com/dryvist/ansible-proxmox-ai/commit/53225b223d573e88fcc0af48681b4c089653c8f8))
* **hermes_agent:** share one memory bank across the trusted Vikunja profiles ([#3135](https://github.com/dryvist/ansible-proxmox-ai/issues/3135)) ([afb2555](https://github.com/dryvist/ansible-proxmox-ai/commit/afb25554a431a8f4aa1b8d4891a5b303fdf21f45))
* **hermes_agent:** start every soul with the shared base and retain a memory file before it moves ([#2994](https://github.com/dryvist/ansible-proxmox-ai/issues/2994)) ([315148e](https://github.com/dryvist/ansible-proxmox-ai/commit/315148eede83b27622d8929e0aa4e4c32176326d))
* **hermes_agent:** stop a converge when a managed profile file changed outside git ([#3006](https://github.com/dryvist/ansible-proxmox-ai/issues/3006)) ([eff75e7](https://github.com/dryvist/ansible-proxmox-ai/commit/eff75e75bcb17e99b5e06a147632b297a8cb6586))
* **hermes_agent:** stop a converge when an installed scheduled job changed outside git ([#3028](https://github.com/dryvist/ansible-proxmox-ai/issues/3028)) ([72f4f95](https://github.com/dryvist/ansible-proxmox-ai/commit/72f4f9573bbd5e7c6449b87fe8ea0f4801093d40))
* **hermes_agent:** switch on skill creation, memory nudges and the curator ([#3345](https://github.com/dryvist/ansible-proxmox-ai/issues/3345)) ([ff3a142](https://github.com/dryvist/ansible-proxmox-ai/commit/ff3a1428e15c0edeef76afc2bca07914a0a1a0a7))
* **hermes_agent:** turn built-in memory off and move old memory files aside ([#2977](https://github.com/dryvist/ansible-proxmox-ai/issues/2977)) ([08a625f](https://github.com/dryvist/ansible-proxmox-ai/commit/08a625f3e0589454b99e05e1636e6faa7ae10fb3))
* **hermes_agent:** turn on tracker agent schedules from one row shape ([#3070](https://github.com/dryvist/ansible-proxmox-ai/issues/3070)) ([12fd0b2](https://github.com/dryvist/ansible-proxmox-ai/commit/12fd0b24118c6141ec1504653287d6500a333a90))
* **hermes_agent:** turn thinking off for tracker profiles ([#3084](https://github.com/dryvist/ansible-proxmox-ai/issues/3084)) ([6bf243c](https://github.com/dryvist/ansible-proxmox-ai/commit/6bf243ca1fba4ff971dd98bb985b60e003b7d1b4))
* **hermes_agent:** weekly AI scouting run for the research agent ([#3372](https://github.com/dryvist/ansible-proxmox-ai/issues/3372)) ([bedca2d](https://github.com/dryvist/ansible-proxmox-ai/commit/bedca2d9bf8bd72c13d3a184ad575b45916e6ca5))
* **hermes_ui_docker:** add an optional fleet board service ([#2988](https://github.com/dryvist/ansible-proxmox-ai/issues/2988)) ([6775747](https://github.com/dryvist/ansible-proxmox-ai/commit/67757470d13c797582d178e2b59235054e1196b7))
* **hermes_ui_docker:** give the fleet board its first administrator and register the declared agents ([#3017](https://github.com/dryvist/ansible-proxmox-ai/issues/3017)) ([8fa5c61](https://github.com/dryvist/ansible-proxmox-ai/commit/8fa5c615c400a1c7d82e433957180dc856db3dd9))
* **hermes:** a tracker profile reaches its memory bank's maintenance tools from its clean-up run ([#3035](https://github.com/dryvist/ansible-proxmox-ai/issues/3035)) ([f5b9111](https://github.com/dryvist/ansible-proxmox-ai/commit/f5b911191b3fc8c4e66bb742ca420b36cc4cde3a))
* **hermes:** apply the shared Slack output rules to every profile ([#3189](https://github.com/dryvist/ansible-proxmox-ai/issues/3189)) ([6723537](https://github.com/dryvist/ansible-proxmox-ai/commit/67235376304c954fe83747e49476990891581f60))
* **hermes:** cap tracker memory bank observations with Hindsight's own setting ([#3067](https://github.com/dryvist/ansible-proxmox-ai/issues/3067)) ([6557a77](https://github.com/dryvist/ansible-proxmox-ai/commit/6557a772368c6652a3bde2c56cb79125b5d8a9fc))
* **hermes:** enable the YouTrack and Zammad clerk profiles ([#3023](https://github.com/dryvist/ansible-proxmox-ai/issues/3023)) ([9d826f4](https://github.com/dryvist/ansible-proxmox-ai/commit/9d826f460f1ae7be3cea7ebc430a485dee769d7a))
* **hermes:** read back the installed version after each converge ([#3208](https://github.com/dryvist/ansible-proxmox-ai/issues/3208)) ([0a8ab2c](https://github.com/dryvist/ansible-proxmox-ai/commit/0a8ab2cf1af7ef00b970360c56cca0b770239f9f))
* **hermes:** supply locked-profile role facts from the run environment ([#3025](https://github.com/dryvist/ansible-proxmox-ai/issues/3025)) ([1b6a2c9](https://github.com/dryvist/ansible-proxmox-ai/commit/1b6a2c99286289b6fc5ba25c33c58aa1c70b027c))
* **inventory:** enable the Hermes zammad-clerk profile ([#3329](https://github.com/dryvist/ansible-proxmox-ai/issues/3329)) ([4d67b8a](https://github.com/dryvist/ansible-proxmox-ai/commit/4d67b8aa5bced3a55929b46425cad5a4b064af29))
* **inventory:** enable the tracker agent profiles and per-caller clerk aliases ([#3013](https://github.com/dryvist/ansible-proxmox-ai/issues/3013)) ([91ca4dd](https://github.com/dryvist/ansible-proxmox-ai/commit/91ca4dd61b7acc6097a073066d76dc2f3df5a592))
* **inventory:** enable the vikunja-clerk profile and its router publication ([#2938](https://github.com/dryvist/ansible-proxmox-ai/issues/2938)) ([664a1fb](https://github.com/dryvist/ansible-proxmox-ai/commit/664a1fbcf8ad904e914a4d1ed53ec1e5140cc783))
* **inventory:** enable the youtrack-clerk and zammad-clerk profiles and their router publications ([#2946](https://github.com/dryvist/ansible-proxmox-ai/issues/2946)) ([df68ed5](https://github.com/dryvist/ansible-proxmox-ai/commit/df68ed5be4fa75c9cafc13dcc3377d98bb05b89d))
* **inventory:** group guests by converge-wave tag ([#3211](https://github.com/dryvist/ansible-proxmox-ai/issues/3211)) ([4a2a858](https://github.com/dryvist/ansible-proxmox-ai/commit/4a2a858d5dd66e1310220e6abaa22942a981b9e2))
* **inventory:** group guests tagged converge-manual-only ([#3204](https://github.com/dryvist/ansible-proxmox-ai/issues/3204)) ([671fea6](https://github.com/dryvist/ansible-proxmox-ai/commit/671fea6c6860136afd9d944d5214a519293e756a))
* **langfuse_docker:** expire blob storage logs after 90 days ([12a7a7a](https://github.com/dryvist/ansible-proxmox-ai/commit/12a7a7ac783471dccc0c9a779b96c2ae8abcfb56))
* **langfuse_docker:** expire blob-storage file-log rows after 90 days ([#2857](https://github.com/dryvist/ansible-proxmox-ai/issues/2857)) ([12a7a7a](https://github.com/dryvist/ansible-proxmox-ai/commit/12a7a7ac783471dccc0c9a779b96c2ae8abcfb56))
* **llm_gpu_serving:** serve co-resident speech beside llama.cpp on the NVIDIA guest ([#2791](https://github.com/dryvist/ansible-proxmox-ai/issues/2791)) ([2590b78](https://github.com/dryvist/ansible-proxmox-ai/commit/2590b7806dd9cd6120ca30d0f50e6752d30498ba))
* **llm_model_campaign:** pin the benchmark revision that adds the gbench nightly recipe ([#2866](https://github.com/dryvist/ansible-proxmox-ai/issues/2866)) ([6ee31ee](https://github.com/dryvist/ansible-proxmox-ai/commit/6ee31ee73877d034d697745db110c8c2b6aae93c))
* **llm_router:** acceptance candidate routes with a registry weak alias ([#3057](https://github.com/dryvist/ansible-proxmox-ai/issues/3057)) ([df85789](https://github.com/dryvist/ansible-proxmox-ai/commit/df85789d1c1bfadd77ffe384a68cffb455c49fc1))
* **llm_router:** add a dedicated vikunja-clerk MCP tier ([#2929](https://github.com/dryvist/ansible-proxmox-ai/issues/2929)) ([554e54c](https://github.com/dryvist/ansible-proxmox-ai/commit/554e54cfe595aaf2897f6708e9039b568777b0e9))
* **llm_router:** add a large role for the Hermes reasoning crons ([#2612](https://github.com/dryvist/ansible-proxmox-ai/issues/2612)) ([4bd4e5d](https://github.com/dryvist/ansible-proxmox-ai/commit/4bd4e5d282a3c6e6f6ae9dcfa942603ff4f6d0ac))
* **llm_router:** add a switched-off Semaphore converge agent ([#2856](https://github.com/dryvist/ansible-proxmox-ai/issues/2856)) ([1229fe6](https://github.com/dryvist/ansible-proxmox-ai/commit/1229fe6711e4059fbc6d21945962414b166e8c33))
* **llm_router:** add the fusion complexity router entry point ([#3213](https://github.com/dryvist/ansible-proxmox-ai/issues/3213)) ([09f7c6f](https://github.com/dryvist/ansible-proxmox-ai/commit/09f7c6f5f5f0e8ce0e678d48e3d214f45b0e5305))
* **llm_router:** add the Hatchet work-loop static key ([#3317](https://github.com/dryvist/ansible-proxmox-ai/issues/3317)) ([133aa00](https://github.com/dryvist/ansible-proxmox-ai/commit/133aa0067dc44a3a376f32f310251f4e7981f986))
* **llm_router:** add the openhands-local-max role ([#3306](https://github.com/dryvist/ansible-proxmox-ai/issues/3306)) ([cf71d2c](https://github.com/dryvist/ansible-proxmox-ai/commit/cf71d2c3127bd287e9e346959b96fd5e9746fc09))
* **llm_router:** add the slack-clerk locked profiles behind gates ([#3272](https://github.com/dryvist/ansible-proxmox-ai/issues/3272)) ([d3b1768](https://github.com/dryvist/ansible-proxmox-ai/commit/d3b1768bd5fd9eb0dd32dd8c7ea7c68cb831c9bf))
* **llm_router:** check tracker agent caller boundaries live ([#3018](https://github.com/dryvist/ansible-proxmox-ai/issues/3018)) ([d2d654e](https://github.com/dryvist/ansible-proxmox-ai/commit/d2d654e11ac5d8d8f9c81bc5dec9990d87c598af))
* **llm_router:** classify fusion requests with a local LLM ([#3318](https://github.com/dryvist/ansible-proxmox-ai/issues/3318)) ([1d6db63](https://github.com/dryvist/ansible-proxmox-ai/commit/1d6db63e1e8c22b549caf59633335c41cabcaa31))
* **llm_router:** default thinking off for the standard and critical CI aliases ([#3227](https://github.com/dryvist/ansible-proxmox-ai/issues/3227)) ([83fe2a9](https://github.com/dryvist/ansible-proxmox-ai/commit/83fe2a96d2af76f4f4c627edf77e109aea9621a3))
* **llm_router:** give each caller key its own tracker clerk variant and tool tier ([#2991](https://github.com/dryvist/ansible-proxmox-ai/issues/2991)) ([c3d7a1f](https://github.com/dryvist/ansible-proxmox-ai/commit/c3d7a1fdf65ecb76c0241dd6e5a018206c1eacb0))
* **llm_router:** give the openhands key a narrow tracker clerk role that reads a task and comments ([#3101](https://github.com/dryvist/ansible-proxmox-ai/issues/3101)) ([ce1d126](https://github.com/dryvist/ansible-proxmox-ai/commit/ce1d12686c5d2885740588efa279543be912cf41))
* **llm_router:** hold the ChatGPT login on one router and relay the others ([#3240](https://github.com/dryvist/ansible-proxmox-ai/issues/3240)) ([481d7a5](https://github.com/dryvist/ansible-proxmox-ai/commit/481d7a52469102a1a5b1fe2350ca05648b2639d3))
* **llm_router:** let a locked Hermes profile hold an app-agent tier ([#2834](https://github.com/dryvist/ansible-proxmox-ai/issues/2834)) ([291e8cc](https://github.com/dryvist/ansible-proxmox-ai/commit/291e8cca7a197f86472e84c1f7fd4a6bbeb52b26))
* **llm_router:** let the workstation proxy key call locked agent models ([#2947](https://github.com/dryvist/ansible-proxmox-ai/issues/2947)) ([fc8061f](https://github.com/dryvist/ansible-proxmox-ai/commit/fc8061f677eb332d078f600f3c35099b7622820e))
* **llm_router:** limit the youtrack-write tier to clerk v1 tools ([#2919](https://github.com/dryvist/ansible-proxmox-ai/issues/2919)) ([08b48cc](https://github.com/dryvist/ansible-proxmox-ai/commit/08b48ccac8ef311ae4702a1914e31e6484011809))
* **llm_router:** pin the ChatGPT login holder by inventory name ([#3298](https://github.com/dryvist/ansible-proxmox-ai/issues/3298)) ([11dc6a4](https://github.com/dryvist/ansible-proxmox-ai/commit/11dc6a4747adb6246886f7d52c0882bdc3b3e0a4))
* **llm_router:** the Zammad clerk signs in with its own tier ([#3059](https://github.com/dryvist/ansible-proxmox-ai/issues/3059)) ([c00022b](https://github.com/dryvist/ansible-proxmox-ai/commit/c00022ba73741f8a004bbf149a3c0187202c6996))
* **llm_serving:** refuse to converge with prefix caching off ([#3071](https://github.com/dryvist/ansible-proxmox-ai/issues/3071)) ([d3756f6](https://github.com/dryvist/ansible-proxmox-ai/commit/d3756f617ceed4509f50a4167665124b554124f6))
* **llm-gpu:** serve Qwen4-35B-A3B on llama.cpp v1.1.1 and retire Qwen3.8 ([#3157](https://github.com/dryvist/ansible-proxmox-ai/issues/3157)) ([a6d40f4](https://github.com/dryvist/ansible-proxmox-ai/commit/a6d40f432eea76844b9b521e65a43bff32b15778))
* **llm-model-trial:** register Qwen4 GGUF quants for llama.cpp benchmarks ([#3146](https://github.com/dryvist/ansible-proxmox-ai/issues/3146)) ([f6dab4c](https://github.com/dryvist/ansible-proxmox-ai/commit/f6dab4c3b45aa7bbf5c5266c547530f2714a5d78))
* **llm-models:** add purpose-named aliases beside the existing names ([#3232](https://github.com/dryvist/ansible-proxmox-ai/issues/3232)) ([2fc83de](https://github.com/dryvist/ansible-proxmox-ai/commit/2fc83de6e6b3b534af36d8d091c30e2ca50c351b))
* **openbao_secrets:** fetch the domain of an extra-path identity outside the agent roster ([#3344](https://github.com/dryvist/ansible-proxmox-ai/issues/3344)) ([0dc15a3](https://github.com/dryvist/ansible-proxmox-ai/commit/0dc15a3e9262e4b0475d61bd4958d7edc2c7d5fe))
* **site:** refuse a tags-only launch that names no tags ([#3079](https://github.com/dryvist/ansible-proxmox-ai/issues/3079)) ([72c964d](https://github.com/dryvist/ansible-proxmox-ai/commit/72c964d546159e564b900bb783a15b53b23af94d))
* **vllm_container_serving:** serve GPU guests from a vLLM container and declare every served id ([#3330](https://github.com/dryvist/ansible-proxmox-ai/issues/3330)) ([9401b66](https://github.com/dryvist/ansible-proxmox-ai/commit/9401b6636c7b2528427b54c1403c9b4380c66a4d))


### Bug Fixes

* **agent_exec:** skip the venv and verify tasks in check mode ([#2787](https://github.com/dryvist/ansible-proxmox-ai/issues/2787)) ([da6d88a](https://github.com/dryvist/ansible-proxmox-ai/commit/da6d88aa86f566ed9658032ae6e20f87d21bfc02))
* **agentgateway_docker:** reach Splunk MCP through the management proxy ([#2902](https://github.com/dryvist/ansible-proxmox-ai/issues/2902)) ([9fe5705](https://github.com/dryvist/ansible-proxmox-ai/commit/9fe57055a25b39e06c13dc91a88cf74322b59889))
* **agents:** load the model catalog and registry for the doctor and drill tags ([#3081](https://github.com/dryvist/ansible-proxmox-ai/issues/3081)) ([afbeebf](https://github.com/dryvist/ansible-proxmox-ai/commit/afbeebf251072bcd1d1ddf54b401e3b54f3105a4))
* **catalog:** reference ai-llm-prompts at floating v1 ([#3307](https://github.com/dryvist/ansible-proxmox-ai/issues/3307)) ([e1932f1](https://github.com/dryvist/ansible-proxmox-ai/commit/e1932f10a4f591f73714cf810e34270ce88bad8b))
* **ci:** call internal workflows at floating major tags ([#3297](https://github.com/dryvist/ansible-proxmox-ai/issues/3297)) ([de01919](https://github.com/dryvist/ansible-proxmox-ai/commit/de01919915bcbc42e96f8615258298187e9912bc))
* **ci:** key the Galaxy cache on branch-tracking git requirement commits ([#3093](https://github.com/dryvist/ansible-proxmox-ai/issues/3093)) ([72636d9](https://github.com/dryvist/ansible-proxmox-ai/commit/72636d9402db6591ab6779eeedc2e1c01cf6e0c2))
* **ci:** key the router-deps cache on git requirement commits through one shared action ([#3096](https://github.com/dryvist/ansible-proxmox-ai/issues/3096)) ([a19f733](https://github.com/dryvist/ansible-proxmox-ai/commit/a19f7337cfecf37610f3e447b09026bcccc73114))
* **ci:** list every router contract playbook in the shard weights ([#2903](https://github.com/dryvist/ansible-proxmox-ai/issues/2903)) ([f45a26f](https://github.com/dryvist/ansible-proxmox-ai/commit/f45a26f4e9764f85d07ac85edf5a32775d9d970a))
* **deps:** install the shared contracts collection from main ([#3205](https://github.com/dryvist/ansible-proxmox-ai/issues/3205)) ([b7de25b](https://github.com/dryvist/ansible-proxmox-ai/commit/b7de25bf2edd1e032b6b547c4adcfe8d7114b16f))
* **deps:** pin ansible-ai-agents to v1.3.5 ([#3226](https://github.com/dryvist/ansible-proxmox-ai/issues/3226)) ([c4ff2b8](https://github.com/dryvist/ansible-proxmox-ai/commit/c4ff2b873aafb958fbddc9a3cc87f434b489a9d5))
* **deps:** reference nix-ai, mlx-benchmarks and ansible-ai-agents at floating majors ([#3299](https://github.com/dryvist/ansible-proxmox-ai/issues/3299)) ([e1468d2](https://github.com/dryvist/ansible-proxmox-ai/commit/e1468d211e55dc4d36776a28bdd02024323ca388))
* **deps:** run homelab-contracts at floating v5 ([#3308](https://github.com/dryvist/ansible-proxmox-ai/issues/3308)) ([83b49b6](https://github.com/dryvist/ansible-proxmox-ai/commit/83b49b620ebd9f1e17627c75e2b0e143d4cc52c9))
* **deps:** update jpe-ansible/ansible-ai-agents to v1.3.10 ([#3268](https://github.com/dryvist/ansible-proxmox-ai/issues/3268)) ([4730ef7](https://github.com/dryvist/ansible-proxmox-ai/commit/4730ef7bd6ba089fec42ab414102e9752ae93daa))
* **deps:** update jpe-ansible/ansible-ai-agents to v1.3.6 ([#3237](https://github.com/dryvist/ansible-proxmox-ai/issues/3237)) ([82714f5](https://github.com/dryvist/ansible-proxmox-ai/commit/82714f5fe727bfd531681f038355858352a9184a))
* **deps:** update jpe-ansible/ansible-ai-agents to v1.3.7 ([#3244](https://github.com/dryvist/ansible-proxmox-ai/issues/3244)) ([282b4ca](https://github.com/dryvist/ansible-proxmox-ai/commit/282b4ca5c6a1d9a7658b92da69985144dfdda5ca))
* **deps:** update jpe-ansible/ansible-ai-agents to v1.3.8 ([#3245](https://github.com/dryvist/ansible-proxmox-ai/issues/3245)) ([7473514](https://github.com/dryvist/ansible-proxmox-ai/commit/7473514adffb715dd733f8391284f93a76555d8c))
* **dify_docker:** store the catalog manifest fixture for the pinned commit ([#3258](https://github.com/dryvist/ansible-proxmox-ai/issues/3258)) ([842a5ca](https://github.com/dryvist/ansible-proxmox-ai/commit/842a5ca0935c4a5cbbcd42d709deebc4dd855abc))
* **dify_docker:** zammad-triage token path names the KV mount ([#2752](https://github.com/dryvist/ansible-proxmox-ai/issues/2752)) ([8960a9e](https://github.com/dryvist/ansible-proxmox-ai/commit/8960a9ea6c2ab2c420111f82383f448f5d0baafa))
* **hermes_agent:** accurate cron comment and gate label; spacing test covers every hour ([#3381](https://github.com/dryvist/ansible-proxmox-ai/issues/3381)) ([4544db4](https://github.com/dryvist/ansible-proxmox-ai/commit/4544db45b5543ef873a28879adfdcec7cd0a12d5))
* **hermes_agent:** anchor the auxiliary rate-limit retry patch on the 0.23.4 retry gate ([#3000](https://github.com/dryvist/ansible-proxmox-ai/issues/3000)) ([eadd130](https://github.com/dryvist/ansible-proxmox-ai/commit/eadd1300c722b3c8a772873460f036e60bc95a99))
* **hermes_agent:** brain watchdog and router gates use the guest proxy on isolated guests ([#3378](https://github.com/dryvist/ansible-proxmox-ai/issues/3378)) ([0b8ae65](https://github.com/dryvist/ansible-proxmox-ai/commit/0b8ae654792a64c460f7bfab5dca8731b99c3bb9))
* **hermes_agent:** browser gate opens an allowlisted page on isolated research guests ([#3375](https://github.com/dryvist/ansible-proxmox-ai/issues/3375)) ([3c9497e](https://github.com/dryvist/ansible-proxmox-ai/commit/3c9497ec75c40defc0ae381dc26742c39e756c4f))
* **hermes_agent:** Browser Use Chromium uses the guest proxy on isolated guests ([#3376](https://github.com/dryvist/ansible-proxmox-ai/issues/3376)) ([dc9db2e](https://github.com/dryvist/ansible-proxmox-ai/commit/dc9db2e2dadc14613d936c1f988eeb6f896bd158))
* **hermes_agent:** build every content bundle from one nix-hermes pin ([#3265](https://github.com/dryvist/ansible-proxmox-ai/issues/3265)) ([ea96d1b](https://github.com/dryvist/ansible-proxmox-ai/commit/ea96d1b7b5755c70b707422cd119107acd6cbe74))
* **hermes_agent:** built-in memory on for research identities ([#3371](https://github.com/dryvist/ansible-proxmox-ai/issues/3371)) ([388462d](https://github.com/dryvist/ansible-proxmox-ai/commit/388462d903947532d3db3f3ab960e069584dd37a))
* **hermes_agent:** converge an isolated identity without the web UI ([#3356](https://github.com/dryvist/ansible-proxmox-ai/issues/3356)) ([b2a9345](https://github.com/dryvist/ansible-proxmox-ai/commit/b2a9345d12a931c2a57058fca6a3010117f4eead))
* **hermes_agent:** create the runtime user before the shared runtime install ([#3242](https://github.com/dryvist/ansible-proxmox-ai/issues/3242)) ([6401cce](https://github.com/dryvist/ansible-proxmox-ai/commit/6401ccea51da4ce7fe42cfc8e7744d72c699c835))
* **hermes_agent:** derive Pepper allowed cron jobs from its owned list ([#3313](https://github.com/dryvist/ansible-proxmox-ai/issues/3313)) ([6653d54](https://github.com/dryvist/ansible-proxmox-ai/commit/6653d548248cc2a8dbb7e59bc3aefdf72d370c72))
* **hermes_agent:** derive Pepper's allowed cron jobs from its owned list ([6653d54](https://github.com/dryvist/ansible-proxmox-ai/commit/6653d548248cc2a8dbb7e59bc3aefdf72d370c72))
* **hermes_agent:** derive the small lane in the cron routing test from the registry ([#2884](https://github.com/dryvist/ansible-proxmox-ai/issues/2884)) ([04be211](https://github.com/dryvist/ansible-proxmox-ai/commit/04be21103b7ef1969a454f67e29c720b33c61e8f))
* **hermes_agent:** drop code_execution from the cron toolsets ([#2675](https://github.com/dryvist/ansible-proxmox-ai/issues/2675)) ([b4a9734](https://github.com/dryvist/ansible-proxmox-ai/commit/b4a9734101cd6a13803df35e4b00895aa6a53eec))
* **hermes_agent:** drop the store listing for finished cron retirements ([#3243](https://github.com/dryvist/ansible-proxmox-ai/issues/3243)) ([07dd62a](https://github.com/dryvist/ansible-proxmox-ai/commit/07dd62aaa8e5039ba3d1faa9b0e61ec44127d1f2))
* **hermes_agent:** fetch companion UI runtimes through the guest egress proxy ([#3361](https://github.com/dryvist/ansible-proxmox-ai/issues/3361)) ([61f28ab](https://github.com/dryvist/ansible-proxmox-ai/commit/61f28ab5d3f22e213bb628f0ec70f3d0d76b4775))
* **hermes_agent:** give profiles their MCP tools' app-agent docs and read every Vikunja page ([#3366](https://github.com/dryvist/ansible-proxmox-ai/issues/3366)) ([cfd416b](https://github.com/dryvist/ansible-proxmox-ai/commit/cfd416bdaf354fef212aeae34a1cad4865b902eb))
* **hermes_agent:** give the bundled skill tree to the runtime user ([#3370](https://github.com/dryvist/ansible-proxmox-ai/issues/3370)) ([c4d8022](https://github.com/dryvist/ansible-proxmox-ai/commit/c4d8022be12fb276500af834eb21a138d4f9764d))
* **hermes_agent:** install build toolchain for hermes-studio ([66b556e](https://github.com/dryvist/ansible-proxmox-ai/commit/66b556ece38b75302a0a1e0a2baf42033096c7e5))
* **hermes_agent:** install the Home Assistant plugin only into a deployed profile home ([#3273](https://github.com/dryvist/ansible-proxmox-ai/issues/3273)) ([f11924d](https://github.com/dryvist/ansible-proxmox-ai/commit/f11924de8956267e34debab8bc52c44026721dbd))
* **hermes_agent:** install the node-gyp toolchain before the companion UI ([#3369](https://github.com/dryvist/ansible-proxmox-ai/issues/3369)) ([66b556e](https://github.com/dryvist/ansible-proxmox-ai/commit/66b556ece38b75302a0a1e0a2baf42033096c7e5))
* **hermes_agent:** keep free-form object tool parameters fillable ([#3247](https://github.com/dryvist/ansible-proxmox-ai/issues/3247)) ([9a2a7b4](https://github.com/dryvist/ansible-proxmox-ai/commit/9a2a7b4d951d4bf056ca7677dd95f60468ff5ea6))
* **hermes_agent:** keep Langfuse tracing off for isolated agents ([#3321](https://github.com/dryvist/ansible-proxmox-ai/issues/3321)) ([002c9fc](https://github.com/dryvist/ansible-proxmox-ai/commit/002c9fc68064cad5e74f0b95520fe22bb028444f))
* **hermes_agent:** keep narrow tag runs working on isolated guests ([#2837](https://github.com/dryvist/ansible-proxmox-ai/issues/2837)) ([5f5e8fe](https://github.com/dryvist/ansible-proxmox-ai/commit/5f5e8fe386a667cac4b32015015126d14c62951f))
* **hermes_agent:** keep operational profiles off the donna identity ([6ee17f0](https://github.com/dryvist/ansible-proxmox-ai/commit/6ee17f02d83fe85921262b18ba985ed584b6d035))
* **hermes_agent:** keep Pepper scheduled runs out of its home channel ([#3359](https://github.com/dryvist/ansible-proxmox-ai/issues/3359)) ([34f6be5](https://github.com/dryvist/ansible-proxmox-ai/commit/34f6be5f8feda4d41d38729266563e2ceeedd4b2))
* **hermes_agent:** keep service-pulse on the fleet cron model ([#2887](https://github.com/dryvist/ansible-proxmox-ai/issues/2887)) ([5912098](https://github.com/dryvist/ansible-proxmox-ai/commit/591209847d1f4fc228d55092a4590ff34e58803e))
* **hermes_agent:** keep the Splunk health review silent when healthy ([#3131](https://github.com/dryvist/ansible-proxmox-ai/issues/3131)) ([40b7770](https://github.com/dryvist/ansible-proxmox-ai/commit/40b7770f6cfb7bc94f8414beff91fb200abfd6b4))
* **hermes_agent:** keep the zammad-ops key off until its apps bucket is granted ([#3365](https://github.com/dryvist/ansible-proxmox-ai/issues/3365)) ([e811a59](https://github.com/dryvist/ansible-proxmox-ai/commit/e811a599f666803c984a99b12399cefe1d23df1b))
* **hermes_agent:** let only the trusted profiles use the shared Vikunja bank ([#3140](https://github.com/dryvist/ansible-proxmox-ai/issues/3140)) ([238a88d](https://github.com/dryvist/ansible-proxmox-ai/commit/238a88daeb94110b4d5555033f78d0cccc16cbdb))
* **hermes_agent:** name the failing isolated identity check ([#3333](https://github.com/dryvist/ansible-proxmox-ai/issues/3333)) ([8b1a70f](https://github.com/dryvist/ansible-proxmox-ai/commit/8b1a70f81edc7f5b6904e363c1e6efe5f25a4422))
* **hermes_agent:** Pepper's scheduled runs post in her own channel ([#3377](https://github.com/dryvist/ansible-proxmox-ai/issues/3377)) ([4780ff4](https://github.com/dryvist/ansible-proxmox-ai/commit/4780ff4ea59e94a5b8d15822858fc0b65c858c47))
* **hermes_agent:** pin clerk souls to the current prompt pack commit ([#2973](https://github.com/dryvist/ansible-proxmox-ai/issues/2973)) ([6c7544b](https://github.com/dryvist/ansible-proxmox-ai/commit/6c7544bcacbe7e0b0a66f034e383b73d6fac7599))
* **hermes_agent:** pin the v1.156.0 soul manifest checksum ([#3063](https://github.com/dryvist/ansible-proxmox-ai/issues/3063)) ([b63e841](https://github.com/dryvist/ansible-proxmox-ai/commit/b63e841a655563b4a16348eb9c9f3036accd3a76))
* **hermes_agent:** prefix profile tool include names with the server id ([#3049](https://github.com/dryvist/ansible-proxmox-ai/issues/3049)) ([91a3344](https://github.com/dryvist/ansible-proxmox-ai/commit/91a33446ffa25508911ebed11be705da40d7373a))
* **hermes_agent:** probe root cron jobs and skip egress prep in probe mode ([#2927](https://github.com/dryvist/ansible-proxmox-ai/issues/2927)) ([179eaba](https://github.com/dryvist/ansible-proxmox-ai/commit/179eaba781e89144c90a62c7ec1bce2a7ae76042))
* **hermes_agent:** re-anchor cron failure routing for Hermes v0.23.5 ([#3199](https://github.com/dryvist/ansible-proxmox-ai/issues/3199)) ([cd599e5](https://github.com/dryvist/ansible-proxmox-ai/commit/cd599e527f8f5bc0c679da6be5052cc4599897c9))
* **hermes_agent:** read a tracker memory bank through its config path ([#3139](https://github.com/dryvist/ansible-proxmox-ai/issues/3139)) ([37a0fc0](https://github.com/dryvist/ansible-proxmox-ai/commit/37a0fc0895993e92890f00066a544e746240ef6f))
* **hermes_agent:** read each declared profile in the base and memory gate ([#3082](https://github.com/dryvist/ansible-proxmox-ai/issues/3082)) ([32fb044](https://github.com/dryvist/ansible-proxmox-ai/commit/32fb044acda8feb8b8106f78fe7e24b8a6880c7b))
* **hermes_agent:** read the Slack home channel from the identity domain ([#3355](https://github.com/dryvist/ansible-proxmox-ai/issues/3355)) ([26cc825](https://github.com/dryvist/ansible-proxmox-ai/commit/26cc82544c8930d01162a9b4b97f55603f587847))
* **hermes_agent:** register gateway MCP servers lazily ([#3251](https://github.com/dryvist/ansible-proxmox-ai/issues/3251)) ([00164ac](https://github.com/dryvist/ansible-proxmox-ai/commit/00164ac2cb2531e58ab231a4d75671889dae648b))
* **hermes_agent:** render one tools block in locked profile config ([#2965](https://github.com/dryvist/ansible-proxmox-ai/issues/2965)) ([73ce16c](https://github.com/dryvist/ansible-proxmox-ai/commit/73ce16c50fe48eca910a3696803885e44efd548f))
* **hermes_agent:** report paused cron jobs as paused in the failure rollup ([#3331](https://github.com/dryvist/ansible-proxmox-ai/issues/3331)) ([fbb7c90](https://github.com/dryvist/ansible-proxmox-ai/commit/fbb7c90a95807a6f4f5ad458d68dd45be002fcd4))
* **hermes_agent:** resolve free-response channels when a profile has no locked key ([#3353](https://github.com/dryvist/ansible-proxmox-ai/issues/3353)) ([be8b6a7](https://github.com/dryvist/ansible-proxmox-ai/commit/be8b6a749e25178e25eef4866f93f075eb159501))
* **hermes_agent:** resolve Slack allow_bots from the roster and defaults only ([#3349](https://github.com/dryvist/ansible-proxmox-ai/issues/3349)) ([c952cc2](https://github.com/dryvist/ansible-proxmox-ai/commit/c952cc2c801a22e9c11ec8d92b02088c4f7a9925))
* **hermes_agent:** resolve the runtime uid in every component run ([#2899](https://github.com/dryvist/ansible-proxmox-ai/issues/2899)) ([6c850f3](https://github.com/dryvist/ansible-proxmox-ai/commit/6c850f3691454bb00cc789f452b1e02c34c56105))
* **hermes_agent:** restart the gateway when a served profile's config or env changes ([#3051](https://github.com/dryvist/ansible-proxmox-ai/issues/3051)) ([348fea1](https://github.com/dryvist/ansible-proxmox-ai/commit/348fea14193b75186f0c5d412b1a320227bb83d7))
* **hermes_agent:** retire the goal judge timeout patch and list the remaining patches ([#2863](https://github.com/dryvist/ansible-proxmox-ai/issues/2863)) ([a58d57b](https://github.com/dryvist/ansible-proxmox-ai/commit/a58d57b2e797b5869bb30f3d59c03c902e9a05ad))
* **hermes_agent:** return profile config backups to the runtime user ([#3362](https://github.com/dryvist/ansible-proxmox-ai/issues/3362)) ([19e5f5c](https://github.com/dryvist/ansible-proxmox-ai/commit/19e5f5cbe31e69cbd98fb297dce6822317685cdb))
* **hermes_agent:** return the bundled skill tree to the runtime user ([c4d8022](https://github.com/dryvist/ansible-proxmox-ai/commit/c4d8022be12fb276500af834eb21a138d4f9764d))
* **hermes_agent:** route cron targets that open a Slack DM to the status channel ([#2923](https://github.com/dryvist/ansible-proxmox-ai/issues/2923)) ([947ccc9](https://github.com/dryvist/ansible-proxmox-ai/commit/947ccc9b3eddb4105c3342cc313fcefb2287acde))
* **hermes_agent:** run no operational profiles on the donna guest ([#3368](https://github.com/dryvist/ansible-proxmox-ai/issues/3368)) ([6ee17f0](https://github.com/dryvist/ansible-proxmox-ai/commit/6ee17f02d83fe85921262b18ba985ed584b6d035))
* **hermes_agent:** run the cron doctor and soul drill only when their tag is named ([#3274](https://github.com/dryvist/ansible-proxmox-ai/issues/3274)) ([b4a83bc](https://github.com/dryvist/ansible-proxmox-ai/commit/b4a83bc2bbee2aef42bb420d5f58d1fbccab36cc))
* **hermes_agent:** run the Slack channel lookup without privilege escalation ([#3387](https://github.com/dryvist/ansible-proxmox-ai/issues/3387)) ([bd9c564](https://github.com/dryvist/ansible-proxmox-ai/commit/bd9c56499a7c8ad3c0ca3363ddfce38b37c912e7))
* **hermes_agent:** stop the test from pinning Hermes release values ([#2915](https://github.com/dryvist/ansible-proxmox-ai/issues/2915)) ([12ce14e](https://github.com/dryvist/ansible-proxmox-ai/commit/12ce14e81ed3c2a10fa293881a9cc09d2a9c2933))
* **hermes_agent:** use the PM-managed uv and the guest proxy for venv extras ([#3255](https://github.com/dryvist/ansible-proxmox-ai/issues/3255)) ([ec6732d](https://github.com/dryvist/ansible-proxmox-ai/commit/ec6732d1281f31b902e7d1b72470a38bdd1955d0))
* **hermes_agent:** verify bun against the release's SHASUMS256.txt ([#2895](https://github.com/dryvist/ansible-proxmox-ai/issues/2895)) ([83d9435](https://github.com/dryvist/ansible-proxmox-ai/commit/83d94357f2b6d1672334b9a4d381ad6f98a2d34c))
* **hermes_agent:** web search on research guests through ddgs engines ([#3367](https://github.com/dryvist/ansible-proxmox-ai/issues/3367)) ([7cfddd4](https://github.com/dryvist/ansible-proxmox-ai/commit/7cfddd4c3bbcaff48473f3b0a81f862700a09ff5))
* **hermes:** deliver locked profile role facts through SOUL.md ([#3052](https://github.com/dryvist/ansible-proxmox-ai/issues/3052)) ([4b65401](https://github.com/dryvist/ansible-proxmox-ai/commit/4b65401bed44096186fdaad90617ab5621975cad))
* **hermes:** hold each Splunk issue to a 4h critical / 24h routine repeat floor ([#2803](https://github.com/dryvist/ansible-proxmox-ai/issues/2803)) ([38c74b7](https://github.com/dryvist/ansible-proxmox-ai/commit/38c74b728399684224efca0a5c89d95caa2422dd))
* **hermes:** keep tracker crons out of their locked profiles ([#3174](https://github.com/dryvist/ansible-proxmox-ai/issues/3174)) ([aff6094](https://github.com/dryvist/ansible-proxmox-ai/commit/aff6094ab6e4cd0e5d043835ca0ae8ba50824bd8))
* **hermes:** narrow vikunja-backlog runs to fit their wall-clock limit ([#3166](https://github.com/dryvist/ansible-proxmox-ai/issues/3166)) ([6dd23fe](https://github.com/dryvist/ansible-proxmox-ai/commit/6dd23fef2fee43ff148ebcd498f0438336dd163e))
* **hermes:** reapply the shared managed config overlay ([#3182](https://github.com/dryvist/ansible-proxmox-ai/issues/3182)) ([85a8659](https://github.com/dryvist/ansible-proxmox-ai/commit/85a865962c40f2a380b551d4aa797a0e6ca57e09))
* **hermes:** release the cron pause when the drain wrapper is hung up ([#3187](https://github.com/dryvist/ansible-proxmox-ai/issues/3187)) ([95f1ab5](https://github.com/dryvist/ansible-proxmox-ai/commit/95f1ab5621bd6c91535e12318dc37a64b9e8f6be))
* **hermes:** run tracker crons inside their own profiles ([#3170](https://github.com/dryvist/ansible-proxmox-ai/issues/3170)) ([59650e2](https://github.com/dryvist/ansible-proxmox-ai/commit/59650e2d8319f148dbd1d85d9eb7057532b85486))
* **hermes:** say what an expired drain interrupts, not why ([#3193](https://github.com/dryvist/ansible-proxmox-ai/issues/3193)) ([6038bcf](https://github.com/dryvist/ansible-proxmox-ai/commit/6038bcf9363856e27f6c6dcac80bf4f03695088f))
* **hermes:** send a reasoning effort the local model accepts ([#3198](https://github.com/dryvist/ansible-proxmox-ai/issues/3198)) ([0fbdbca](https://github.com/dryvist/ansible-proxmox-ai/commit/0fbdbca40a2f3b84ad5556fcb3eadd03ce49223d))
* **hermes:** share Slack display and cron delivery settings through managed scope ([#3173](https://github.com/dryvist/ansible-proxmox-ai/issues/3173)) ([ae73130](https://github.com/dryvist/ansible-proxmox-ai/commit/ae731307bb1d785712f9eca33c25d1006934fe52))
* **hermes:** use prompt pack v1.153.0 and let one agent's role variants share its memory bank ([#3031](https://github.com/dryvist/ansible-proxmox-ai/issues/3031)) ([5509b35](https://github.com/dryvist/ansible-proxmox-ai/commit/5509b3565cc4fd0642458c9e769adfe80fa0bba6))
* **inventory:** derive Hermes identity markers from the agent roster ([#3224](https://github.com/dryvist/ansible-proxmox-ai/issues/3224)) ([839393d](https://github.com/dryvist/ansible-proxmox-ai/commit/839393d73aadd60a10b48c43514be2c01ea64ed2))
* **inventory:** keep the GPU serving cache writable on the NVIDIA llama.cpp guest ([#2801](https://github.com/dryvist/ansible-proxmox-ai/issues/2801)) ([2a19fff](https://github.com/dryvist/ansible-proxmox-ai/commit/2a19fffd7db93eb679862415d827a25c300d8a95))
* **inventory:** keep the youtrack-clerk and zammad-clerk profiles off until their tool tiers register ([#2968](https://github.com/dryvist/ansible-proxmox-ai/issues/2968)) ([c247b16](https://github.com/dryvist/ansible-proxmox-ai/commit/c247b16db3e3eb26caa317bb55fe2355014fb8b0))
* **inventory:** keep the zammad-clerk profile off until its AppRole exists ([#3123](https://github.com/dryvist/ansible-proxmox-ai/issues/3123)) ([34d1fc7](https://github.com/dryvist/ansible-proxmox-ai/commit/34d1fc7eb758e4a40650c15841c0dea912cd60e4))
* **inventory:** take the isolated posture from the proxied-egress tag set ([#3231](https://github.com/dryvist/ansible-proxmox-ai/issues/3231)) ([59d66bb](https://github.com/dryvist/ansible-proxmox-ai/commit/59d66bb6a008f4df6195941ece652b9726966eaa))
* **langgraph_docker:** build the prompt catalog at its major version tag ([#3215](https://github.com/dryvist/ansible-proxmox-ai/issues/3215)) ([f3b7afb](https://github.com/dryvist/ansible-proxmox-ai/commit/f3b7afb99beeccc44d4069864431a52bbcd3c61e))
* **llm_gpu_serving:** install the NCCL runtime the audio.cpp CUDA server links ([#2810](https://github.com/dryvist/ansible-proxmox-ai/issues/2810)) ([c8a47fe](https://github.com/dryvist/ansible-proxmox-ai/commit/c8a47fe56c3c91ef61f92944fcd48e9165f3e163))
* **llm_gpu_serving:** keep the co-resident path off the active profile unit ([#2806](https://github.com/dryvist/ansible-proxmox-ai/issues/2806)) ([d93437e](https://github.com/dryvist/ansible-proxmox-ai/commit/d93437e43b2ac24b1358b215f74f1ccfa3b2bfa3))
* **llm_gpu_serving:** let a co-resident download run beside named GPU processes ([#2802](https://github.com/dryvist/ansible-proxmox-ai/issues/2802)) ([687cdf0](https://github.com/dryvist/ansible-proxmox-ai/commit/687cdf0e9760275fae88b10fb2e8c6a78abdda58))
* **llm_gpu_serving:** pin audio.cpp to the newest build Debian 13 can load ([#2820](https://github.com/dryvist/ansible-proxmox-ai/issues/2820)) ([4a748f2](https://github.com/dryvist/ansible-proxmox-ai/commit/4a748f22e7bd4204cc73c144aa619c7c8fd79d7f))
* **llm_gpu_serving:** run audio.cpp on its portable Vulkan build ([#2817](https://github.com/dryvist/ansible-proxmox-ai/issues/2817)) ([b2cfe33](https://github.com/dryvist/ansible-proxmox-ai/commit/b2cfe3327686d9f1c1db7aa98e5594db7b1778bc))
* **llm_gpu_serving:** serve audio.cpp on the GPU under the router's model ids ([#2814](https://github.com/dryvist/ansible-proxmox-ai/issues/2814)) ([3ce1042](https://github.com/dryvist/ansible-proxmox-ai/commit/3ce1042db12381baca1579e6ae4d31481dfef35f))
* **llm_router:** a locked profile holds its tier over a same-named roster entry ([#2960](https://github.com/dryvist/ansible-proxmox-ai/issues/2960)) ([ce41201](https://github.com/dryvist/ansible-proxmox-ai/commit/ce41201bc60ab0b3e0b040b17f4ec1fb940e3834))
* **llm_router:** add member keys' direct and speech routes to their team allowlist ([#2777](https://github.com/dryvist/ansible-proxmox-ai/issues/2777)) ([72b3aa8](https://github.com/dryvist/ansible-proxmox-ai/commit/72b3aa84483331b03efe28fa889d9872f9a185a2))
* **llm_router:** admit member keys' clerk models in their tier team ([#3117](https://github.com/dryvist/ansible-proxmox-ai/issues/3117)) ([cd80f1a](https://github.com/dryvist/ansible-proxmox-ai/commit/cd80f1a5c22752aa663254cf21ef2a0204a0e448))
* **llm_router:** allow acceptance candidate grants on local-only Hermes keys ([#3061](https://github.com/dryvist/ansible-proxmox-ai/issues/3061)) ([6493dfa](https://github.com/dryvist/ansible-proxmox-ai/commit/6493dfa8ac93aa02fe92c47a0641f161bf189932))
* **llm_router:** allow the donna gateway key to call the large role ([#3257](https://github.com/dryvist/ansible-proxmox-ai/issues/3257)) ([e3829c8](https://github.com/dryvist/ansible-proxmox-ai/commit/e3829c88ba0b40e1084552076b2bc6a8d449eb1a))
* **llm_router:** disable go-beam-free, which the provider no longer lists ([#3127](https://github.com/dryvist/ansible-proxmox-ai/issues/3127)) ([14e0fce](https://github.com/dryvist/ansible-proxmox-ai/commit/14e0fce37d1f0e54514e21dfd1575d7dbed15bf2))
* **llm_router:** disable go-longcat-2.0, which the provider no longer lists ([#2759](https://github.com/dryvist/ansible-proxmox-ai/issues/2759)) ([8f92cc2](https://github.com/dryvist/ansible-proxmox-ai/commit/8f92cc2f02b8e320ef15b35b272dad5df8fe5139))
* **llm_router:** disable go-step-5-preview and go-kimi-k2.7-code, which the provider does not list ([240395f](https://github.com/dryvist/ansible-proxmox-ai/commit/240395feddc615d6ffafccc8fed26200cb81c05a))
* **llm_router:** disable two OpenCode Go models the provider does not list ([#3104](https://github.com/dryvist/ansible-proxmox-ai/issues/3104)) ([240395f](https://github.com/dryvist/ansible-proxmox-ai/commit/240395feddc615d6ffafccc8fed26200cb81c05a))
* **llm_router:** drop the go-claude-haiku-5-5 registry entry ([#3203](https://github.com/dryvist/ansible-proxmox-ai/issues/3203)) ([532b6ff](https://github.com/dryvist/ansible-proxmox-ai/commit/532b6ffab9f9e17d3a2993489dba28fed527eed7))
* **llm_router:** exempt acceptance candidate routes from the render parity guard ([#3062](https://github.com/dryvist/ansible-proxmox-ai/issues/3062)) ([24b08e6](https://github.com/dryvist/ansible-proxmox-ai/commit/24b08e68d20b65a2c840c4fdf15026c87ceb337b))
* **llm_router:** exempt locked-profile agent models from registry parity ([#2948](https://github.com/dryvist/ansible-proxmox-ai/issues/2948)) ([85f2271](https://github.com/dryvist/ansible-proxmox-ai/commit/85f227145fb81573d95bd0ee90ddccf46c7136c1))
* **llm_router:** give each purpose-named lane alias its twin lane behavior ([#3238](https://github.com/dryvist/ansible-proxmox-ai/issues/3238)) ([564693f](https://github.com/dryvist/ansible-proxmox-ai/commit/564693f8ae99339ff01930a1b7ed2e39a18dcde7))
* **llm_router:** give every agent deployment an explicit empty fallback list ([#3341](https://github.com/dryvist/ansible-proxmox-ai/issues/3341)) ([7ad83ac](https://github.com/dryvist/ansible-proxmox-ai/commit/7ad83ac7884ce60a30d6243088b1f6bb52a2267b))
* **llm_router:** give public-tier keys their mapped inbox clerk role ([#3053](https://github.com/dryvist/ansible-proxmox-ai/issues/3053)) ([0ccc8d0](https://github.com/dryvist/ansible-proxmox-ai/commit/0ccc8d0ec90700c9bf17dd379c71fbde9fd41f51))
* **llm_router:** keep Claude models out of fallback chains ([#2910](https://github.com/dryvist/ansible-proxmox-ai/issues/2910)) ([501d339](https://github.com/dryvist/ansible-proxmox-ai/commit/501d3396d909327cae327804ad95cb1e69c1d273))
* **llm_router:** keep the YouTrack tier to the tools its server serves ([#3064](https://github.com/dryvist/ansible-proxmox-ai/issues/3064)) ([1bfce9c](https://github.com/dryvist/ansible-proxmox-ai/commit/1bfce9c7e84f93b494d424e8a15559dd23344eb9))
* **llm_router:** let the workstation key call the direct chat and speech routes ([#2772](https://github.com/dryvist/ansible-proxmox-ai/issues/2772)) ([a4aef6c](https://github.com/dryvist/ansible-proxmox-ai/commit/a4aef6c441b643c344f78fcbac640fa0c3374819))
* **llm_router:** name what the untrusted classifier treats as sensitive ([#3054](https://github.com/dryvist/ansible-proxmox-ai/issues/3054)) ([1beaec3](https://github.com/dryvist/ansible-proxmox-ai/commit/1beaec30db9429ec932a54340083c75aff67591d))
* **llm_router:** native tracker tool address and per-bot tool rows ([#3046](https://github.com/dryvist/ansible-proxmox-ai/issues/3046)) ([e16552b](https://github.com/dryvist/ansible-proxmox-ai/commit/e16552b93c7a0c77b122ccb4871d69f5b2cffadb))
* **llm_router:** post router drift as one low-priority summary ([#3302](https://github.com/dryvist/ansible-proxmox-ai/issues/3302)) ([49534d0](https://github.com/dryvist/ansible-proxmox-ai/commit/49534d0a3b9efa111083c77e1eef50be16d5a73e))
* **llm_router:** read the tool-server value of each tracker role tier ([#3043](https://github.com/dryvist/ansible-proxmox-ai/issues/3043)) ([5d3de79](https://github.com/dryvist/ansible-proxmox-ai/commit/5d3de797f454d0d97d370bda66aeb0b2aa958a03))
* **llm_router:** remove the ChatGPT device-code log even when sign-in fails ([#3249](https://github.com/dryvist/ansible-proxmox-ai/issues/3249)) ([1104183](https://github.com/dryvist/ansible-proxmox-ai/commit/1104183dea66cdc7c7f919562599275d3ee9d427))
* **llm_router:** render the bearer auth type the router accepts for HTTP tool servers ([#3040](https://github.com/dryvist/ansible-proxmox-ai/issues/3040)) ([0cc2724](https://github.com/dryvist/ansible-proxmox-ai/commit/0cc27246d56e47516ab70c7a64dc9471517b6209))
* **llm_router:** render the clerk default alias outside the registry alias map ([#3034](https://github.com/dryvist/ansible-proxmox-ai/issues/3034)) ([5f19fa3](https://github.com/dryvist/ansible-proxmox-ai/commit/5f19fa348ad2eb32da3b0ddf5402b4051564fea5))
* **llm_router:** report a role whose model the catalog lacks instead of failing drift check ([#3120](https://github.com/dryvist/ansible-proxmox-ai/issues/3120)) ([d866a82](https://github.com/dryvist/ansible-proxmox-ai/commit/d866a82a853ad4125ab0b391d2c1affc7a7ce2d9))
* **llm_router:** restore green develop contract checks after [#3248](https://github.com/dryvist/ansible-proxmox-ai/issues/3248) and [#3257](https://github.com/dryvist/ansible-proxmox-ai/issues/3257) ([#3266](https://github.com/dryvist/ansible-proxmox-ai/issues/3266)) ([69726aa](https://github.com/dryvist/ansible-proxmox-ai/commit/69726aa5b8dfdf9ec01bab97e64076627ff92a53))
* **llm_router:** send the oMLX served id for the Studio primary model ([#3326](https://github.com/dryvist/ansible-proxmox-ai/issues/3326)) ([e9f8e24](https://github.com/dryvist/ansible-proxmox-ai/commit/e9f8e24b1640d5fffe0257149407f840e7c240b9))
* **llm_router:** servable-parity gate compares served ids ([#3384](https://github.com/dryvist/ansible-proxmox-ai/issues/3384)) ([1a208f1](https://github.com/dryvist/ansible-proxmox-ai/commit/1a208f1a736c0cece7efcf8646a459a2e2e117c5))
* **llm_router:** source the agent-quota bearer from the secret store and gate its route ([#2849](https://github.com/dryvist/ansible-proxmox-ai/issues/2849)) ([c8c1afb](https://github.com/dryvist/ansible-proxmox-ai/commit/c8c1afbd07f1afd9ad3df943122c11c803eb7a08))
* **llm_router:** state the label limit in present terms ([9cff506](https://github.com/dryvist/ansible-proxmox-ai/commit/9cff5067a56bd1a86c935f484aa16484aa972d88))
* **llm_router:** state the metric label limit in present terms ([#2922](https://github.com/dryvist/ansible-proxmox-ai/issues/2922)) ([9cff506](https://github.com/dryvist/ansible-proxmox-ai/commit/9cff5067a56bd1a86c935f484aa16484aa972d88))
* **llm_router:** stop rendering Hermes job tags as Prometheus labels ([#2918](https://github.com/dryvist/ansible-proxmox-ai/issues/2918)) ([ff890ed](https://github.com/dryvist/ansible-proxmox-ai/commit/ff890ed878ec84c23d89c3f5c791b460d22d6100))
* **llm_router:** treat a ChatGPT login as an auth.json holding an access token ([#3253](https://github.com/dryvist/ansible-proxmox-ai/issues/3253)) ([3b044eb](https://github.com/dryvist/ansible-proxmox-ai/commit/3b044eb87b9fb0d7ed57f9e97f60e09242e5029c))
* **llm_router:** youtrack clerk can list work items and find tags ([#3056](https://github.com/dryvist/ansible-proxmox-ai/issues/3056)) ([6b735c4](https://github.com/dryvist/ansible-proxmox-ai/commit/6b735c4ef13dcaeefba858234c791e15c74996b4))
* **llm-gpu:** start the Qwen4 profile on llama.cpp v1.1.1 within the card ([#3185](https://github.com/dryvist/ansible-proxmox-ai/issues/3185)) ([30dee0a](https://github.com/dryvist/ansible-proxmox-ai/commit/30dee0a7ed364126fb40df60b05fe0ee88f45b06))
* **llm-model-trial:** re-pin Qwen4 GGUF artifacts to the live upstream revision ([#3151](https://github.com/dryvist/ansible-proxmox-ai/issues/3151)) ([7777303](https://github.com/dryvist/ansible-proxmox-ai/commit/7777303afcf3725b3f81965ee9e5980c6c8c5d5d))
* **llm-models:** route the 4080 small lane by the model id llama.cpp serves ([#2767](https://github.com/dryvist/ansible-proxmox-ai/issues/2767)) ([25539eb](https://github.com/dryvist/ansible-proxmox-ai/commit/25539eb46deeb39a7889a40da467b4eb399d4f40))
* **openbao_secrets:** build every roster agent's secret domain in one loop ([#3223](https://github.com/dryvist/ansible-proxmox-ai/issues/3223)) ([89fe7c1](https://github.com/dryvist/ansible-proxmox-ai/commit/89fe7c142554302ebb29af2cb8c02490235af454))
* **openbao_secrets:** fetch no YouTrack secret for the pepper identity ([#3358](https://github.com/dryvist/ansible-proxmox-ai/issues/3358)) ([45bbae6](https://github.com/dryvist/ansible-proxmox-ai/commit/45bbae63fb6ff62a14f3cfbbd41e9fcdde097fcf))
* **openbao_secrets:** ignore the tags_required refusal tag when scoping the pre-fetch ([#3116](https://github.com/dryvist/ansible-proxmox-ai/issues/3116)) ([444612a](https://github.com/dryvist/ansible-proxmox-ai/commit/444612a891f806442855698897bd4aae59bcdcf6))
* **openbao:** keep ai/langfuse out of the local-llm domain so its Langfuse keys stop colliding with ai/hermes ([#3322](https://github.com/dryvist/ansible-proxmox-ai/issues/3322)) ([923d294](https://github.com/dryvist/ansible-proxmox-ai/commit/923d29455bf5de450a052e3aace5679ba366c0ff))
* point homelab-contracts references at jpe-ansible ([#3148](https://github.com/dryvist/ansible-proxmox-ai/issues/3148)) ([113c62b](https://github.com/dryvist/ansible-proxmox-ai/commit/113c62bab1184833dbf5efaffcbf1116b5cd226b))
* **renovate:** keep the seven-day hold on LiteLLM releases ([#2939](https://github.com/dryvist/ansible-proxmox-ai/issues/2939)) ([008b6b0](https://github.com/dryvist/ansible-proxmox-ai/commit/008b6b0421c189fe389bf48a924d596cbb183e08))
* **requirements:** hold homelab-contracts at v5.84.0 until the Qwen4 migration ([#3172](https://github.com/dryvist/ansible-proxmox-ai/issues/3172)) ([a5fdd9e](https://github.com/dryvist/ansible-proxmox-ai/commit/a5fdd9e68f328fb1e6324c4bc25fadafd4260089))


### Performance

* **ci:** run only the router contracts a broad change can reach ([#3304](https://github.com/dryvist/ansible-proxmox-ai/issues/3304)) ([2c873e1](https://github.com/dryvist/ansible-proxmox-ai/commit/2c873e1d5cd8e2d2f548ead40fa82bc5f0f820fc))
* **hermes_agent:** deploy plugins only into the selected profiles' homes ([#3111](https://github.com/dryvist/ansible-proxmox-ai/issues/3111)) ([e7c4c4f](https://github.com/dryvist/ansible-proxmox-ai/commit/e7c4c4f5c2f91fdbe39c8214064957bf9cb69ecc))
* **hermes_agent:** fix the shared projections once before the cron plan ([#3234](https://github.com/dryvist/ansible-proxmox-ai/issues/3234)) ([615d969](https://github.com/dryvist/ansible-proxmox-ai/commit/615d96927eeb0480759210bfb409293340bc96be))
* **hermes_agent:** reconcile the direct crons in one pass ([#2844](https://github.com/dryvist/ansible-proxmox-ai/issues/2844)) ([4972030](https://github.com/dryvist/ansible-proxmox-ai/commit/49720309cf4a4f587ef11ddf0b837af0b501f66c))
* **openbao_secrets:** pre-fetch only the domains a mapped Hermes tag reads ([#3112](https://github.com/dryvist/ansible-proxmox-ai/issues/3112)) ([2845836](https://github.com/dryvist/ansible-proxmox-ai/commit/2845836d593cc18e88d4df3fe6cc20101e89cef8))

## [2.125.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.124.0...v2.125.0) (2026-12-08)


### Features

* **hermes_agent:** answer bots and untagged messages in agent channels ([#3346](https://github.com/dryvist/ansible-proxmox-ai/issues/3346)) ([1130fbf](https://github.com/dryvist/ansible-proxmox-ai/commit/1130fbffb2de27771eeb1e54eea0afd14bea791a))
* **llm_router:** add the Hatchet work-loop static key ([#3317](https://github.com/dryvist/ansible-proxmox-ai/issues/3317)) ([133aa00](https://github.com/dryvist/ansible-proxmox-ai/commit/133aa0067dc44a3a376f32f310251f4e7981f986))

## [2.124.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.123.0...v2.124.0) (2026-12-07)


### Features

* **hermes_agent:** record the isolated router key sources as booleans (3340) ([925aee8](https://github.com/dryvist/ansible-proxmox-ai/commit/925aee8f5e867e0d692651d11d5c3f9ad78196f7))
* **hermes_agent:** render Slack free-response channels from the config leaf (3338) ([6b47bc6](https://github.com/dryvist/ansible-proxmox-ai/commit/6b47bc6cbb6d594bc02fc2520884f122665e5d3c))
* **hermes_agent:** schedule Pepper's release watch on the status channel (3339) ([b69035d](https://github.com/dryvist/ansible-proxmox-ai/commit/b69035d721d595bf151b70ea5d841997b52cfbcf))

## [2.123.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.122.0...v2.123.0) (2026-12-07)


### Features

* **agent:** zcode run j-e624761db1c4aa1c ([8b1a70f](https://github.com/dryvist/ansible-proxmox-ai/commit/8b1a70f81edc7f5b6904e363c1e6efe5f25a4422))
* **inventory:** enable the Hermes zammad-clerk profile ([#3329](https://github.com/dryvist/ansible-proxmox-ai/issues/3329)) ([4d67b8a](https://github.com/dryvist/ansible-proxmox-ai/commit/4d67b8aa5bced3a55929b46425cad5a4b064af29))


### Bug Fixes

* **hermes_agent:** name the failing isolated identity check ([#3333](https://github.com/dryvist/ansible-proxmox-ai/issues/3333)) ([8b1a70f](https://github.com/dryvist/ansible-proxmox-ai/commit/8b1a70f81edc7f5b6904e363c1e6efe5f25a4422))
* **hermes_agent:** report paused cron jobs as paused in the failure rollup ([#3331](https://github.com/dryvist/ansible-proxmox-ai/issues/3331)) ([fbb7c90](https://github.com/dryvist/ansible-proxmox-ai/commit/fbb7c90a95807a6f4f5ad458d68dd45be002fcd4))

## [2.122.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.121.1...v2.122.0) (2026-12-07)


### Features

* **agent:** zcode run j-b5669ed60a6e3a65 ([e9f8e24](https://github.com/dryvist/ansible-proxmox-ai/commit/e9f8e24b1640d5fffe0257149407f840e7c240b9))


### Bug Fixes

* **llm_router:** send the oMLX served id for the Studio primary model ([#3326](https://github.com/dryvist/ansible-proxmox-ai/issues/3326)) ([e9f8e24](https://github.com/dryvist/ansible-proxmox-ai/commit/e9f8e24b1640d5fffe0257149407f840e7c240b9))

## [2.121.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.121.0...v2.121.1) (2026-12-07)


### Bug Fixes

* **hermes_agent:** keep Langfuse tracing off for isolated agents ([#3321](https://github.com/dryvist/ansible-proxmox-ai/issues/3321)) ([002c9fc](https://github.com/dryvist/ansible-proxmox-ai/commit/002c9fc68064cad5e74f0b95520fe22bb028444f))
* **openbao:** keep ai/langfuse out of the local-llm domain so its Langfuse keys stop colliding with ai/hermes ([#3322](https://github.com/dryvist/ansible-proxmox-ai/issues/3322)) ([923d294](https://github.com/dryvist/ansible-proxmox-ai/commit/923d29455bf5de450a052e3aace5679ba366c0ff))

## [2.121.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.120.2...v2.121.0) (2026-12-07)


### Features

* **hermes_agent:** schedule the hourly PR shepherd sweep ([#3314](https://github.com/dryvist/ansible-proxmox-ai/issues/3314)) ([ab7692d](https://github.com/dryvist/ansible-proxmox-ai/commit/ab7692d7f894be8441fd1306e9ada184be8dcb50))
* **llm_router:** classify fusion requests with a local LLM ([#3318](https://github.com/dryvist/ansible-proxmox-ai/issues/3318)) ([1d6db63](https://github.com/dryvist/ansible-proxmox-ai/commit/1d6db63e1e8c22b549caf59633335c41cabcaa31))

## [2.120.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.120.1...v2.120.2) (2026-12-07)


### Bug Fixes

* **hermes_agent:** derive Pepper allowed cron jobs from its owned list ([#3313](https://github.com/dryvist/ansible-proxmox-ai/issues/3313)) ([6653d54](https://github.com/dryvist/ansible-proxmox-ai/commit/6653d548248cc2a8dbb7e59bc3aefdf72d370c72))
* **hermes_agent:** derive Pepper's allowed cron jobs from its owned list ([6653d54](https://github.com/dryvist/ansible-proxmox-ai/commit/6653d548248cc2a8dbb7e59bc3aefdf72d370c72))

## [2.120.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.120.0...v2.120.1) (2026-12-06)


### Bug Fixes

* **llm_router:** post router drift as one low-priority summary ([#3302](https://github.com/dryvist/ansible-proxmox-ai/issues/3302)) ([49534d0](https://github.com/dryvist/ansible-proxmox-ai/commit/49534d0a3b9efa111083c77e1eef50be16d5a73e))

## [2.120.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.119.0...v2.120.0) (2026-12-06)


### Features

* **llm_router:** pin the ChatGPT login holder by inventory name ([#3298](https://github.com/dryvist/ansible-proxmox-ai/issues/3298)) ([11dc6a4](https://github.com/dryvist/ansible-proxmox-ai/commit/11dc6a4747adb6246886f7d52c0882bdc3b3e0a4))


### Bug Fixes

* **catalog:** reference ai-llm-prompts at floating v1 ([#3307](https://github.com/dryvist/ansible-proxmox-ai/issues/3307)) ([e1932f1](https://github.com/dryvist/ansible-proxmox-ai/commit/e1932f10a4f591f73714cf810e34270ce88bad8b))
* **deps:** run homelab-contracts at floating v5 ([#3308](https://github.com/dryvist/ansible-proxmox-ai/issues/3308)) ([83b49b6](https://github.com/dryvist/ansible-proxmox-ai/commit/83b49b620ebd9f1e17627c75e2b0e143d4cc52c9))


### Performance

* **ci:** run only the router contracts a broad change can reach ([#3304](https://github.com/dryvist/ansible-proxmox-ai/issues/3304)) ([2c873e1](https://github.com/dryvist/ansible-proxmox-ai/commit/2c873e1d5cd8e2d2f548ead40fa82bc5f0f820fc))

## [2.119.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.118.0...v2.119.0) (2026-12-06)


### Features

* **agent:** opencode-qwen run j-9fd760bbec73cedc ([bbbd95d](https://github.com/dryvist/ansible-proxmox-ai/commit/bbbd95d85107bb87638496e422459ff1bd4cdc0c))
* **agent:** record job changes ([#3290](https://github.com/dryvist/ansible-proxmox-ai/issues/3290)) ([bbbd95d](https://github.com/dryvist/ansible-proxmox-ai/commit/bbbd95d85107bb87638496e422459ff1bd4cdc0c))
* **llm_router:** add the slack-clerk locked profiles behind gates ([#3272](https://github.com/dryvist/ansible-proxmox-ai/issues/3272)) ([d3b1768](https://github.com/dryvist/ansible-proxmox-ai/commit/d3b1768bd5fd9eb0dd32dd8c7ea7c68cb831c9bf))


### Bug Fixes

* **ci:** call internal workflows at floating major tags ([#3297](https://github.com/dryvist/ansible-proxmox-ai/issues/3297)) ([de01919](https://github.com/dryvist/ansible-proxmox-ai/commit/de01919915bcbc42e96f8615258298187e9912bc))
* **deps:** reference nix-ai, mlx-benchmarks and ansible-ai-agents at floating majors ([#3299](https://github.com/dryvist/ansible-proxmox-ai/issues/3299)) ([e1468d2](https://github.com/dryvist/ansible-proxmox-ai/commit/e1468d211e55dc4d36776a28bdd02024323ca388))

## [2.118.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.117.0...v2.118.0) (2026-12-06)


### Features

* **hermes_agent:** archive inherited Pepper profile homes on request ([#3293](https://github.com/dryvist/ansible-proxmox-ai/issues/3293)) ([5efbcae](https://github.com/dryvist/ansible-proxmox-ai/commit/5efbcae5018a8b9f77bdc095cdce3a2ccf8b8359))
* **hermes_agent:** derive Langfuse project keys from the agent roster ([#3285](https://github.com/dryvist/ansible-proxmox-ai/issues/3285)) ([2d1a0a2](https://github.com/dryvist/ansible-proxmox-ai/commit/2d1a0a22c4a9e0dd5951df5ec0fff4a831b45458))

## [2.117.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.116.0...v2.117.0) (2026-12-06)


### Features

* **hermes_agent:** read each identity's generated job API key ([#3276](https://github.com/dryvist/ansible-proxmox-ai/issues/3276)) ([6d60d53](https://github.com/dryvist/ansible-proxmox-ai/commit/6d60d5318497cb072350b28ef0d54dc088871ba6))


### Bug Fixes

* **deps:** install the shared contracts collection from main ([#3205](https://github.com/dryvist/ansible-proxmox-ai/issues/3205)) ([b7de25b](https://github.com/dryvist/ansible-proxmox-ai/commit/b7de25bf2edd1e032b6b547c4adcfe8d7114b16f))

## [2.116.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.115.0...v2.116.0) (2026-12-06)


### Features

* **hermes_agent:** gate later converge waves on earlier wave proof ([#3239](https://github.com/dryvist/ansible-proxmox-ai/issues/3239)) ([a329348](https://github.com/dryvist/ansible-proxmox-ai/commit/a329348f8dfb1933d7464cbb59ad0e1da28a0b95))
* **hermes_agent:** report the gateway startup timeline after verification ([#3241](https://github.com/dryvist/ansible-proxmox-ai/issues/3241)) ([462c2f5](https://github.com/dryvist/ansible-proxmox-ai/commit/462c2f59cfe6eefd71bdbd90cdb6631c2759bdd7))
* **llm_router:** hold the ChatGPT login on one router and relay the others ([#3240](https://github.com/dryvist/ansible-proxmox-ai/issues/3240)) ([481d7a5](https://github.com/dryvist/ansible-proxmox-ai/commit/481d7a52469102a1a5b1fe2350ca05648b2639d3))
* **llm-models:** add purpose-named aliases beside the existing names ([#3232](https://github.com/dryvist/ansible-proxmox-ai/issues/3232)) ([2fc83de](https://github.com/dryvist/ansible-proxmox-ai/commit/2fc83de6e6b3b534af36d8d091c30e2ca50c351b))


### Bug Fixes

* **deps:** update jpe-ansible/ansible-ai-agents to v1.3.10 ([#3268](https://github.com/dryvist/ansible-proxmox-ai/issues/3268)) ([4730ef7](https://github.com/dryvist/ansible-proxmox-ai/commit/4730ef7bd6ba089fec42ab414102e9752ae93daa))
* **deps:** update jpe-ansible/ansible-ai-agents to v1.3.6 ([#3237](https://github.com/dryvist/ansible-proxmox-ai/issues/3237)) ([82714f5](https://github.com/dryvist/ansible-proxmox-ai/commit/82714f5fe727bfd531681f038355858352a9184a))
* **deps:** update jpe-ansible/ansible-ai-agents to v1.3.7 ([#3244](https://github.com/dryvist/ansible-proxmox-ai/issues/3244)) ([282b4ca](https://github.com/dryvist/ansible-proxmox-ai/commit/282b4ca5c6a1d9a7658b92da69985144dfdda5ca))
* **deps:** update jpe-ansible/ansible-ai-agents to v1.3.8 ([#3245](https://github.com/dryvist/ansible-proxmox-ai/issues/3245)) ([7473514](https://github.com/dryvist/ansible-proxmox-ai/commit/7473514adffb715dd733f8391284f93a76555d8c))
* **dify_docker:** store the catalog manifest fixture for the pinned commit ([#3258](https://github.com/dryvist/ansible-proxmox-ai/issues/3258)) ([842a5ca](https://github.com/dryvist/ansible-proxmox-ai/commit/842a5ca0935c4a5cbbcd42d709deebc4dd855abc))
* **hermes_agent:** build every content bundle from one nix-hermes pin ([#3265](https://github.com/dryvist/ansible-proxmox-ai/issues/3265)) ([ea96d1b](https://github.com/dryvist/ansible-proxmox-ai/commit/ea96d1b7b5755c70b707422cd119107acd6cbe74))
* **hermes_agent:** create the runtime user before the shared runtime install ([#3242](https://github.com/dryvist/ansible-proxmox-ai/issues/3242)) ([6401cce](https://github.com/dryvist/ansible-proxmox-ai/commit/6401ccea51da4ce7fe42cfc8e7744d72c699c835))
* **hermes_agent:** drop the store listing for finished cron retirements ([#3243](https://github.com/dryvist/ansible-proxmox-ai/issues/3243)) ([07dd62a](https://github.com/dryvist/ansible-proxmox-ai/commit/07dd62aaa8e5039ba3d1faa9b0e61ec44127d1f2))
* **hermes_agent:** install the Home Assistant plugin only into a deployed profile home ([#3273](https://github.com/dryvist/ansible-proxmox-ai/issues/3273)) ([f11924d](https://github.com/dryvist/ansible-proxmox-ai/commit/f11924de8956267e34debab8bc52c44026721dbd))
* **hermes_agent:** keep free-form object tool parameters fillable ([#3247](https://github.com/dryvist/ansible-proxmox-ai/issues/3247)) ([9a2a7b4](https://github.com/dryvist/ansible-proxmox-ai/commit/9a2a7b4d951d4bf056ca7677dd95f60468ff5ea6))
* **hermes_agent:** register gateway MCP servers lazily ([#3251](https://github.com/dryvist/ansible-proxmox-ai/issues/3251)) ([00164ac](https://github.com/dryvist/ansible-proxmox-ai/commit/00164ac2cb2531e58ab231a4d75671889dae648b))
* **hermes_agent:** run the cron doctor and soul drill only when their tag is named ([#3274](https://github.com/dryvist/ansible-proxmox-ai/issues/3274)) ([b4a83bc](https://github.com/dryvist/ansible-proxmox-ai/commit/b4a83bc2bbee2aef42bb420d5f58d1fbccab36cc))
* **hermes_agent:** use the PM-managed uv and the guest proxy for venv extras ([#3255](https://github.com/dryvist/ansible-proxmox-ai/issues/3255)) ([ec6732d](https://github.com/dryvist/ansible-proxmox-ai/commit/ec6732d1281f31b902e7d1b72470a38bdd1955d0))
* **inventory:** take the isolated posture from the proxied-egress tag set ([#3231](https://github.com/dryvist/ansible-proxmox-ai/issues/3231)) ([59d66bb](https://github.com/dryvist/ansible-proxmox-ai/commit/59d66bb6a008f4df6195941ece652b9726966eaa))
* **llm_router:** allow the donna gateway key to call the large role ([#3257](https://github.com/dryvist/ansible-proxmox-ai/issues/3257)) ([e3829c8](https://github.com/dryvist/ansible-proxmox-ai/commit/e3829c88ba0b40e1084552076b2bc6a8d449eb1a))
* **llm_router:** give each purpose-named lane alias its twin lane behavior ([#3238](https://github.com/dryvist/ansible-proxmox-ai/issues/3238)) ([564693f](https://github.com/dryvist/ansible-proxmox-ai/commit/564693f8ae99339ff01930a1b7ed2e39a18dcde7))
* **llm_router:** remove the ChatGPT device-code log even when sign-in fails ([#3249](https://github.com/dryvist/ansible-proxmox-ai/issues/3249)) ([1104183](https://github.com/dryvist/ansible-proxmox-ai/commit/1104183dea66cdc7c7f919562599275d3ee9d427))
* **llm_router:** restore green develop contract checks after [#3248](https://github.com/dryvist/ansible-proxmox-ai/issues/3248) and [#3257](https://github.com/dryvist/ansible-proxmox-ai/issues/3257) ([#3266](https://github.com/dryvist/ansible-proxmox-ai/issues/3266)) ([69726aa](https://github.com/dryvist/ansible-proxmox-ai/commit/69726aa5b8dfdf9ec01bab97e64076627ff92a53))
* **llm_router:** treat a ChatGPT login as an auth.json holding an access token ([#3253](https://github.com/dryvist/ansible-proxmox-ai/issues/3253)) ([3b044eb](https://github.com/dryvist/ansible-proxmox-ai/commit/3b044eb87b9fb0d7ed57f9e97f60e09242e5029c))


### Performance

* **hermes_agent:** fix the shared projections once before the cron plan ([#3234](https://github.com/dryvist/ansible-proxmox-ai/issues/3234)) ([615d969](https://github.com/dryvist/ansible-proxmox-ai/commit/615d96927eeb0480759210bfb409293340bc96be))

## [2.115.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.114.0...v2.115.0) (2026-12-05)


### Features

* **llm_router:** add the fusion complexity router entry point ([#3213](https://github.com/dryvist/ansible-proxmox-ai/issues/3213)) ([09f7c6f](https://github.com/dryvist/ansible-proxmox-ai/commit/09f7c6f5f5f0e8ce0e678d48e3d214f45b0e5305))
* **llm_router:** default thinking off for the standard and critical CI aliases ([#3227](https://github.com/dryvist/ansible-proxmox-ai/issues/3227)) ([83fe2a9](https://github.com/dryvist/ansible-proxmox-ai/commit/83fe2a96d2af76f4f4c627edf77e109aea9621a3))


### Bug Fixes

* **deps:** pin ansible-ai-agents to v1.3.5 ([#3226](https://github.com/dryvist/ansible-proxmox-ai/issues/3226)) ([c4ff2b8](https://github.com/dryvist/ansible-proxmox-ai/commit/c4ff2b873aafb958fbddc9a3cc87f434b489a9d5))
* **inventory:** derive Hermes identity markers from the agent roster ([#3224](https://github.com/dryvist/ansible-proxmox-ai/issues/3224)) ([839393d](https://github.com/dryvist/ansible-proxmox-ai/commit/839393d73aadd60a10b48c43514be2c01ea64ed2))
* **langgraph_docker:** build the prompt catalog at its major version tag ([#3215](https://github.com/dryvist/ansible-proxmox-ai/issues/3215)) ([f3b7afb](https://github.com/dryvist/ansible-proxmox-ai/commit/f3b7afb99beeccc44d4069864431a52bbcd3c61e))
* **openbao_secrets:** build every roster agent's secret domain in one loop ([#3223](https://github.com/dryvist/ansible-proxmox-ai/issues/3223)) ([89fe7c1](https://github.com/dryvist/ansible-proxmox-ai/commit/89fe7c142554302ebb29af2cb8c02490235af454))

## [2.114.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.113.0...v2.114.0) (2026-12-05)


### Features

* **hermes:** read back the installed version after each converge ([#3208](https://github.com/dryvist/ansible-proxmox-ai/issues/3208)) ([0a8ab2c](https://github.com/dryvist/ansible-proxmox-ai/commit/0a8ab2cf1af7ef00b970360c56cca0b770239f9f))
* **inventory:** group guests by converge-wave tag ([#3211](https://github.com/dryvist/ansible-proxmox-ai/issues/3211)) ([4a2a858](https://github.com/dryvist/ansible-proxmox-ai/commit/4a2a858d5dd66e1310220e6abaa22942a981b9e2))
* **inventory:** group guests tagged converge-manual-only ([#3204](https://github.com/dryvist/ansible-proxmox-ai/issues/3204)) ([671fea6](https://github.com/dryvist/ansible-proxmox-ai/commit/671fea6c6860136afd9d944d5214a519293e756a))


### Bug Fixes

* **llm_router:** drop the go-claude-haiku-5-5 registry entry ([#3203](https://github.com/dryvist/ansible-proxmox-ai/issues/3203)) ([532b6ff](https://github.com/dryvist/ansible-proxmox-ai/commit/532b6ffab9f9e17d3a2993489dba28fed527eed7))

## [2.113.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.112.1...v2.113.0) (2026-12-05)


### Features

* **hermes:** apply the shared Slack output rules to every profile ([#3189](https://github.com/dryvist/ansible-proxmox-ai/issues/3189)) ([6723537](https://github.com/dryvist/ansible-proxmox-ai/commit/67235376304c954fe83747e49476990891581f60))


### Bug Fixes

* **hermes_agent:** re-anchor cron failure routing for Hermes v0.23.5 ([#3199](https://github.com/dryvist/ansible-proxmox-ai/issues/3199)) ([cd599e5](https://github.com/dryvist/ansible-proxmox-ai/commit/cd599e527f8f5bc0c679da6be5052cc4599897c9))
* **hermes:** release the cron pause when the drain wrapper is hung up ([#3187](https://github.com/dryvist/ansible-proxmox-ai/issues/3187)) ([95f1ab5](https://github.com/dryvist/ansible-proxmox-ai/commit/95f1ab5621bd6c91535e12318dc37a64b9e8f6be))
* **hermes:** say what an expired drain interrupts, not why ([#3193](https://github.com/dryvist/ansible-proxmox-ai/issues/3193)) ([6038bcf](https://github.com/dryvist/ansible-proxmox-ai/commit/6038bcf9363856e27f6c6dcac80bf4f03695088f))
* **hermes:** send a reasoning effort the local model accepts ([#3198](https://github.com/dryvist/ansible-proxmox-ai/issues/3198)) ([0fbdbca](https://github.com/dryvist/ansible-proxmox-ai/commit/0fbdbca40a2f3b84ad5556fcb3eadd03ce49223d))

## [2.112.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.112.0...v2.112.1) (2026-12-05)


### Bug Fixes

* **hermes:** reapply the shared managed config overlay ([#3182](https://github.com/dryvist/ansible-proxmox-ai/issues/3182)) ([85a8659](https://github.com/dryvist/ansible-proxmox-ai/commit/85a865962c40f2a380b551d4aa797a0e6ca57e09))
* **llm-gpu:** start the Qwen4 profile on llama.cpp v1.1.1 within the card ([#3185](https://github.com/dryvist/ansible-proxmox-ai/issues/3185)) ([30dee0a](https://github.com/dryvist/ansible-proxmox-ai/commit/30dee0a7ed364126fb40df60b05fe0ee88f45b06))

## [2.112.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.111.1...v2.112.0) (2026-12-05)


### Features

* **llm-gpu:** serve Qwen4-35B-A3B on llama.cpp v1.1.1 and retire Qwen3.8 ([#3157](https://github.com/dryvist/ansible-proxmox-ai/issues/3157)) ([a6d40f4](https://github.com/dryvist/ansible-proxmox-ai/commit/a6d40f432eea76844b9b521e65a43bff32b15778))

## [2.111.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.111.0...v2.111.1) (2026-12-05)


### Bug Fixes

* **hermes:** keep tracker crons out of their locked profiles ([#3174](https://github.com/dryvist/ansible-proxmox-ai/issues/3174)) ([aff6094](https://github.com/dryvist/ansible-proxmox-ai/commit/aff6094ab6e4cd0e5d043835ca0ae8ba50824bd8))
* **hermes:** narrow vikunja-backlog runs to fit their wall-clock limit ([#3166](https://github.com/dryvist/ansible-proxmox-ai/issues/3166)) ([6dd23fe](https://github.com/dryvist/ansible-proxmox-ai/commit/6dd23fef2fee43ff148ebcd498f0438336dd163e))
* **hermes:** run tracker crons inside their own profiles ([#3170](https://github.com/dryvist/ansible-proxmox-ai/issues/3170)) ([59650e2](https://github.com/dryvist/ansible-proxmox-ai/commit/59650e2d8319f148dbd1d85d9eb7057532b85486))
* **hermes:** share Slack display and cron delivery settings through managed scope ([#3173](https://github.com/dryvist/ansible-proxmox-ai/issues/3173)) ([ae73130](https://github.com/dryvist/ansible-proxmox-ai/commit/ae731307bb1d785712f9eca33c25d1006934fe52))
* **requirements:** hold homelab-contracts at v5.84.0 until the Qwen4 migration ([#3172](https://github.com/dryvist/ansible-proxmox-ai/issues/3172)) ([a5fdd9e](https://github.com/dryvist/ansible-proxmox-ai/commit/a5fdd9e68f328fb1e6324c4bc25fadafd4260089))

## [2.111.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.110.0...v2.111.0) (2026-12-04)


### Features

* **agent:** zcode run j-eb39799e3fc70d55 ([b2dae10](https://github.com/dryvist/ansible-proxmox-ai/commit/b2dae10f59dfe8618d92234682c3dad8c7d0fb28))

## [2.110.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.109.0...v2.110.0) (2026-12-04)


### Features

* **llm-model-trial:** register Qwen4 GGUF quants for llama.cpp benchmarks ([#3146](https://github.com/dryvist/ansible-proxmox-ai/issues/3146)) ([f6dab4c](https://github.com/dryvist/ansible-proxmox-ai/commit/f6dab4c3b45aa7bbf5c5266c547530f2714a5d78))


### Bug Fixes

* **llm-model-trial:** re-pin Qwen4 GGUF artifacts to the live upstream revision ([#3151](https://github.com/dryvist/ansible-proxmox-ai/issues/3151)) ([7777303](https://github.com/dryvist/ansible-proxmox-ai/commit/7777303afcf3725b3f81965ee9e5980c6c8c5d5d))
* point homelab-contracts references at jpe-ansible ([#3148](https://github.com/dryvist/ansible-proxmox-ai/issues/3148)) ([113c62b](https://github.com/dryvist/ansible-proxmox-ai/commit/113c62bab1184833dbf5efaffcbf1116b5cd226b))

## [2.109.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.108.3...v2.109.0) (2026-12-04)


### Features

* **hermes_agent:** share one memory bank across the trusted Vikunja profiles ([#3135](https://github.com/dryvist/ansible-proxmox-ai/issues/3135)) ([afb2555](https://github.com/dryvist/ansible-proxmox-ai/commit/afb25554a431a8f4aa1b8d4891a5b303fdf21f45))


### Bug Fixes

* **hermes_agent:** let only the trusted profiles use the shared Vikunja bank ([#3140](https://github.com/dryvist/ansible-proxmox-ai/issues/3140)) ([238a88d](https://github.com/dryvist/ansible-proxmox-ai/commit/238a88daeb94110b4d5555033f78d0cccc16cbdb))
* **hermes_agent:** read a tracker memory bank through its config path ([#3139](https://github.com/dryvist/ansible-proxmox-ai/issues/3139)) ([37a0fc0](https://github.com/dryvist/ansible-proxmox-ai/commit/37a0fc0895993e92890f00066a544e746240ef6f))

## [2.108.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.108.2...v2.108.3) (2026-12-03)


### Bug Fixes

* **hermes_agent:** keep the Splunk health review silent when healthy ([#3131](https://github.com/dryvist/ansible-proxmox-ai/issues/3131)) ([40b7770](https://github.com/dryvist/ansible-proxmox-ai/commit/40b7770f6cfb7bc94f8414beff91fb200abfd6b4))

## [2.108.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.108.1...v2.108.2) (2026-12-02)


### Bug Fixes

* **llm_router:** disable go-beam-free, which the provider no longer lists ([#3127](https://github.com/dryvist/ansible-proxmox-ai/issues/3127)) ([14e0fce](https://github.com/dryvist/ansible-proxmox-ai/commit/14e0fce37d1f0e54514e21dfd1575d7dbed15bf2))

## [2.108.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.108.0...v2.108.1) (2026-12-01)


### Bug Fixes

* **inventory:** keep the zammad-clerk profile off until its AppRole exists ([#3123](https://github.com/dryvist/ansible-proxmox-ai/issues/3123)) ([34d1fc7](https://github.com/dryvist/ansible-proxmox-ai/commit/34d1fc7eb758e4a40650c15841c0dea912cd60e4))

## [2.108.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.107.1...v2.108.0) (2026-12-01)


### Features

* **hermes_agent:** cap clerk profiles at 36 agent turns ([#3105](https://github.com/dryvist/ansible-proxmox-ai/issues/3105)) ([723d65a](https://github.com/dryvist/ansible-proxmox-ai/commit/723d65aea62c977bc76f70ecfd5129ec477215b5))
* **hermes_agent:** deploy only the selected profiles with hermes_agent_profile_select ([#3107](https://github.com/dryvist/ansible-proxmox-ai/issues/3107)) ([5b3996a](https://github.com/dryvist/ansible-proxmox-ai/commit/5b3996a1685cefc1289d26d9e25686c00a204e3e))
* **hermes_agent:** read Pepper's secrets from leaves named by service ([#3091](https://github.com/dryvist/ansible-proxmox-ai/issues/3091)) ([5a4eb21](https://github.com/dryvist/ansible-proxmox-ai/commit/5a4eb21000885957a0fecc2d0d5512c55869b9f1))
* **llm_router:** give the openhands key a narrow tracker clerk role that reads a task and comments ([#3101](https://github.com/dryvist/ansible-proxmox-ai/issues/3101)) ([ce1d126](https://github.com/dryvist/ansible-proxmox-ai/commit/ce1d12686c5d2885740588efa279543be912cf41))


### Bug Fixes

* **llm_router:** admit member keys' clerk models in their tier team ([#3117](https://github.com/dryvist/ansible-proxmox-ai/issues/3117)) ([cd80f1a](https://github.com/dryvist/ansible-proxmox-ai/commit/cd80f1a5c22752aa663254cf21ef2a0204a0e448))
* **llm_router:** disable go-step-5-preview and go-kimi-k2.7-code, which the provider does not list ([240395f](https://github.com/dryvist/ansible-proxmox-ai/commit/240395feddc615d6ffafccc8fed26200cb81c05a))
* **llm_router:** disable two OpenCode Go models the provider does not list ([#3104](https://github.com/dryvist/ansible-proxmox-ai/issues/3104)) ([240395f](https://github.com/dryvist/ansible-proxmox-ai/commit/240395feddc615d6ffafccc8fed26200cb81c05a))
* **llm_router:** report a role whose model the catalog lacks instead of failing drift check ([#3120](https://github.com/dryvist/ansible-proxmox-ai/issues/3120)) ([d866a82](https://github.com/dryvist/ansible-proxmox-ai/commit/d866a82a853ad4125ab0b391d2c1affc7a7ce2d9))
* **openbao_secrets:** ignore the tags_required refusal tag when scoping the pre-fetch ([#3116](https://github.com/dryvist/ansible-proxmox-ai/issues/3116)) ([444612a](https://github.com/dryvist/ansible-proxmox-ai/commit/444612a891f806442855698897bd4aae59bcdcf6))


### Performance

* **hermes_agent:** deploy plugins only into the selected profiles' homes ([#3111](https://github.com/dryvist/ansible-proxmox-ai/issues/3111)) ([e7c4c4f](https://github.com/dryvist/ansible-proxmox-ai/commit/e7c4c4f5c2f91fdbe39c8214064957bf9cb69ecc))
* **openbao_secrets:** pre-fetch only the domains a mapped Hermes tag reads ([#3112](https://github.com/dryvist/ansible-proxmox-ai/issues/3112)) ([2845836](https://github.com/dryvist/ansible-proxmox-ai/commit/2845836d593cc18e88d4df3fe6cc20101e89cef8))

## [2.107.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.107.0...v2.107.1) (2026-11-30)


### Bug Fixes

* **ci:** key the Galaxy cache on branch-tracking git requirement commits ([#3093](https://github.com/dryvist/ansible-proxmox-ai/issues/3093)) ([72636d9](https://github.com/dryvist/ansible-proxmox-ai/commit/72636d9402db6591ab6779eeedc2e1c01cf6e0c2))
* **ci:** key the router-deps cache on git requirement commits through one shared action ([#3096](https://github.com/dryvist/ansible-proxmox-ai/issues/3096)) ([a19f733](https://github.com/dryvist/ansible-proxmox-ai/commit/a19f7337cfecf37610f3e447b09026bcccc73114))

## [2.107.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.106.0...v2.107.0) (2026-11-30)


### Features

* **hermes_agent:** stop a converge when an installed scheduled job changed outside git ([#3028](https://github.com/dryvist/ansible-proxmox-ai/issues/3028)) ([72f4f95](https://github.com/dryvist/ansible-proxmox-ai/commit/72f4f9573bbd5e7c6449b87fe8ea0f4801093d40))
* **hermes_agent:** turn thinking off for tracker profiles ([#3084](https://github.com/dryvist/ansible-proxmox-ai/issues/3084)) ([6bf243c](https://github.com/dryvist/ansible-proxmox-ai/commit/6bf243ca1fba4ff971dd98bb985b60e003b7d1b4))
* **hermes_ui_docker:** give the fleet board its first administrator and register the declared agents ([#3017](https://github.com/dryvist/ansible-proxmox-ai/issues/3017)) ([8fa5c61](https://github.com/dryvist/ansible-proxmox-ai/commit/8fa5c615c400a1c7d82e433957180dc856db3dd9))

## [2.106.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.105.0...v2.106.0) (2026-11-29)


### Features

* **hermes_agent:** add opt-in cron doctor and soul edit drill tags ([#3078](https://github.com/dryvist/ansible-proxmox-ai/issues/3078)) ([5e86856](https://github.com/dryvist/ansible-proxmox-ai/commit/5e868565b54d3c327b1576c4d04d344d950741de))
* **hermes_agent:** read back the base text and memory switches in the verification gate ([#3016](https://github.com/dryvist/ansible-proxmox-ai/issues/3016)) ([b601894](https://github.com/dryvist/ansible-proxmox-ai/commit/b6018941f97686b83145b4552a316317b68bcddc))
* **hermes:** a tracker profile reaches its memory bank's maintenance tools from its clean-up run ([#3035](https://github.com/dryvist/ansible-proxmox-ai/issues/3035)) ([f5b9111](https://github.com/dryvist/ansible-proxmox-ai/commit/f5b911191b3fc8c4e66bb742ca420b36cc4cde3a))
* **llm_router:** the Zammad clerk signs in with its own tier ([#3059](https://github.com/dryvist/ansible-proxmox-ai/issues/3059)) ([c00022b](https://github.com/dryvist/ansible-proxmox-ai/commit/c00022ba73741f8a004bbf149a3c0187202c6996))
* **site:** refuse a tags-only launch that names no tags ([#3079](https://github.com/dryvist/ansible-proxmox-ai/issues/3079)) ([72c964d](https://github.com/dryvist/ansible-proxmox-ai/commit/72c964d546159e564b900bb783a15b53b23af94d))


### Bug Fixes

* **agents:** load the model catalog and registry for the doctor and drill tags ([#3081](https://github.com/dryvist/ansible-proxmox-ai/issues/3081)) ([afbeebf](https://github.com/dryvist/ansible-proxmox-ai/commit/afbeebf251072bcd1d1ddf54b401e3b54f3105a4))
* **hermes_agent:** read each declared profile in the base and memory gate ([#3082](https://github.com/dryvist/ansible-proxmox-ai/issues/3082)) ([32fb044](https://github.com/dryvist/ansible-proxmox-ai/commit/32fb044acda8feb8b8106f78fe7e24b8a6880c7b))

## [2.105.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.104.0...v2.105.0) (2026-11-29)


### Features

* **hermes_agent:** keep dashboard SOUL.md edits and print their diff ([#3073](https://github.com/dryvist/ansible-proxmox-ai/issues/3073)) ([a306001](https://github.com/dryvist/ansible-proxmox-ai/commit/a30600158804f0bc27fc400faafc2ed83f0669fd))
* **hermes_agent:** turn on tracker agent schedules from one row shape ([#3070](https://github.com/dryvist/ansible-proxmox-ai/issues/3070)) ([12fd0b2](https://github.com/dryvist/ansible-proxmox-ai/commit/12fd0b24118c6141ec1504653287d6500a333a90))
* **hermes:** cap tracker memory bank observations with Hindsight's own setting ([#3067](https://github.com/dryvist/ansible-proxmox-ai/issues/3067)) ([6557a77](https://github.com/dryvist/ansible-proxmox-ai/commit/6557a772368c6652a3bde2c56cb79125b5d8a9fc))
* **llm_serving:** refuse to converge with prefix caching off ([#3071](https://github.com/dryvist/ansible-proxmox-ai/issues/3071)) ([d3756f6](https://github.com/dryvist/ansible-proxmox-ai/commit/d3756f617ceed4509f50a4167665124b554124f6))

## [2.104.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.103.6...v2.104.0) (2026-11-29)


### Features

* **llm_router:** acceptance candidate routes with a registry weak alias ([#3057](https://github.com/dryvist/ansible-proxmox-ai/issues/3057)) ([df85789](https://github.com/dryvist/ansible-proxmox-ai/commit/df85789d1c1bfadd77ffe384a68cffb455c49fc1))


### Bug Fixes

* **hermes_agent:** pin the v1.156.0 soul manifest checksum ([#3063](https://github.com/dryvist/ansible-proxmox-ai/issues/3063)) ([b63e841](https://github.com/dryvist/ansible-proxmox-ai/commit/b63e841a655563b4a16348eb9c9f3036accd3a76))
* **llm_router:** allow acceptance candidate grants on local-only Hermes keys ([#3061](https://github.com/dryvist/ansible-proxmox-ai/issues/3061)) ([6493dfa](https://github.com/dryvist/ansible-proxmox-ai/commit/6493dfa8ac93aa02fe92c47a0641f161bf189932))
* **llm_router:** exempt acceptance candidate routes from the render parity guard ([#3062](https://github.com/dryvist/ansible-proxmox-ai/issues/3062)) ([24b08e6](https://github.com/dryvist/ansible-proxmox-ai/commit/24b08e68d20b65a2c840c4fdf15026c87ceb337b))
* **llm_router:** keep the YouTrack tier to the tools its server serves ([#3064](https://github.com/dryvist/ansible-proxmox-ai/issues/3064)) ([1bfce9c](https://github.com/dryvist/ansible-proxmox-ai/commit/1bfce9c7e84f93b494d424e8a15559dd23344eb9))
* **llm_router:** youtrack clerk can list work items and find tags ([#3056](https://github.com/dryvist/ansible-proxmox-ai/issues/3056)) ([6b735c4](https://github.com/dryvist/ansible-proxmox-ai/commit/6b735c4ef13dcaeefba858234c791e15c74996b4))

## [2.103.6](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.103.5...v2.103.6) (2026-11-28)


### Bug Fixes

* **hermes_agent:** prefix profile tool include names with the server id ([#3049](https://github.com/dryvist/ansible-proxmox-ai/issues/3049)) ([91a3344](https://github.com/dryvist/ansible-proxmox-ai/commit/91a33446ffa25508911ebed11be705da40d7373a))
* **hermes_agent:** restart the gateway when a served profile's config or env changes ([#3051](https://github.com/dryvist/ansible-proxmox-ai/issues/3051)) ([348fea1](https://github.com/dryvist/ansible-proxmox-ai/commit/348fea14193b75186f0c5d412b1a320227bb83d7))
* **hermes:** deliver locked profile role facts through SOUL.md ([#3052](https://github.com/dryvist/ansible-proxmox-ai/issues/3052)) ([4b65401](https://github.com/dryvist/ansible-proxmox-ai/commit/4b65401bed44096186fdaad90617ab5621975cad))
* **llm_router:** give public-tier keys their mapped inbox clerk role ([#3053](https://github.com/dryvist/ansible-proxmox-ai/issues/3053)) ([0ccc8d0](https://github.com/dryvist/ansible-proxmox-ai/commit/0ccc8d0ec90700c9bf17dd379c71fbde9fd41f51))
* **llm_router:** name what the untrusted classifier treats as sensitive ([#3054](https://github.com/dryvist/ansible-proxmox-ai/issues/3054)) ([1beaec3](https://github.com/dryvist/ansible-proxmox-ai/commit/1beaec30db9429ec932a54340083c75aff67591d))

## [2.103.5](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.103.4...v2.103.5) (2026-11-28)


### Bug Fixes

* **llm_router:** native tracker tool address and per-bot tool rows ([#3046](https://github.com/dryvist/ansible-proxmox-ai/issues/3046)) ([e16552b](https://github.com/dryvist/ansible-proxmox-ai/commit/e16552b93c7a0c77b122ccb4871d69f5b2cffadb))

## [2.103.4](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.103.3...v2.103.4) (2026-11-28)


### Bug Fixes

* **llm_router:** read the tool-server value of each tracker role tier ([#3043](https://github.com/dryvist/ansible-proxmox-ai/issues/3043)) ([5d3de79](https://github.com/dryvist/ansible-proxmox-ai/commit/5d3de797f454d0d97d370bda66aeb0b2aa958a03))

## [2.103.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.103.2...v2.103.3) (2026-11-28)


### Bug Fixes

* **llm_router:** render the bearer auth type the router accepts for HTTP tool servers ([#3040](https://github.com/dryvist/ansible-proxmox-ai/issues/3040)) ([0cc2724](https://github.com/dryvist/ansible-proxmox-ai/commit/0cc27246d56e47516ab70c7a64dc9471517b6209))

## [2.103.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.103.1...v2.103.2) (2026-11-28)


### Bug Fixes

* **hermes:** use prompt pack v1.153.0 and let one agent's role variants share its memory bank ([#3031](https://github.com/dryvist/ansible-proxmox-ai/issues/3031)) ([5509b35](https://github.com/dryvist/ansible-proxmox-ai/commit/5509b3565cc4fd0642458c9e769adfe80fa0bba6))

## [2.103.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.103.0...v2.103.1) (2026-11-28)


### Bug Fixes

* **llm_router:** render the clerk default alias outside the registry alias map ([#3034](https://github.com/dryvist/ansible-proxmox-ai/issues/3034)) ([5f19fa3](https://github.com/dryvist/ansible-proxmox-ai/commit/5f19fa348ad2eb32da3b0ddf5402b4051564fea5))

## [2.103.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.102.0...v2.103.0) (2026-11-28)


### Features

* **hermes:** enable the YouTrack and Zammad clerk profiles ([#3023](https://github.com/dryvist/ansible-proxmox-ai/issues/3023)) ([9d826f4](https://github.com/dryvist/ansible-proxmox-ai/commit/9d826f460f1ae7be3cea7ebc430a485dee769d7a))

## [2.102.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.101.0...v2.102.0) (2026-11-28)


### Features

* **llm_router:** check tracker agent caller boundaries live ([#3018](https://github.com/dryvist/ansible-proxmox-ai/issues/3018)) ([d2d654e](https://github.com/dryvist/ansible-proxmox-ai/commit/d2d654e11ac5d8d8f9c81bc5dec9990d87c598af))

## [2.101.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.100.0...v2.101.0) (2026-11-28)


### Features

* **hermes:** supply locked-profile role facts from the run environment ([#3025](https://github.com/dryvist/ansible-proxmox-ai/issues/3025)) ([1b6a2c9](https://github.com/dryvist/ansible-proxmox-ai/commit/1b6a2c99286289b6fc5ba25c33c58aa1c70b027c))

## [2.100.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.99.0...v2.100.0) (2026-11-28)


### Features

* **hermes_agent:** give the trusted tracker profiles their memory banks ([#3009](https://github.com/dryvist/ansible-proxmox-ai/issues/3009)) ([b55cd37](https://github.com/dryvist/ansible-proxmox-ai/commit/b55cd3787aa9471f1215baf467815abff25851f9))

## [2.99.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.98.0...v2.99.0) (2026-11-28)


### Features

* **inventory:** enable the tracker agent profiles and per-caller clerk aliases ([#3013](https://github.com/dryvist/ansible-proxmox-ai/issues/3013)) ([91ca4dd](https://github.com/dryvist/ansible-proxmox-ai/commit/91ca4dd61b7acc6097a073066d76dc2f3df5a592))

## [2.98.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.97.0...v2.98.0) (2026-11-28)


### Features

* **hermes_agent:** stop a converge when a managed profile file changed outside git ([#3006](https://github.com/dryvist/ansible-proxmox-ai/issues/3006)) ([eff75e7](https://github.com/dryvist/ansible-proxmox-ai/commit/eff75e75bcb17e99b5e06a147632b297a8cb6586))

## [2.97.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.96.0...v2.97.0) (2026-11-28)


### Features

* **hermes_agent:** declare the three tracker agent schedules with catalog prompts at an hourly watch cadence ([#3005](https://github.com/dryvist/ansible-proxmox-ai/issues/3005)) ([3ba9b0f](https://github.com/dryvist/ansible-proxmox-ai/commit/3ba9b0f08b6fbbcb905dfa4b6625f74225ce4906))

## [2.96.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.95.1...v2.96.0) (2026-11-28)


### Features

* **hermes_agent:** declare one tracker clerk profile per calling role and the triage, nightly and windows profiles ([#3004](https://github.com/dryvist/ansible-proxmox-ai/issues/3004)) ([a3a5c38](https://github.com/dryvist/ansible-proxmox-ai/commit/a3a5c38dcc4785ed3fefdcf47f62788f8aa0c8fe))

## [2.95.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.95.0...v2.95.1) (2026-11-28)


### Bug Fixes

* **hermes_agent:** anchor the auxiliary rate-limit retry patch on the 0.23.4 retry gate ([#3000](https://github.com/dryvist/ansible-proxmox-ai/issues/3000)) ([eadd130](https://github.com/dryvist/ansible-proxmox-ai/commit/eadd1300c722b3c8a772873460f036e60bc95a99))

## [2.95.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.94.0...v2.95.0) (2026-11-28)


### Features

* **llm_router:** give each caller key its own tracker clerk variant and tool tier ([#2991](https://github.com/dryvist/ansible-proxmox-ai/issues/2991)) ([c3d7a1f](https://github.com/dryvist/ansible-proxmox-ai/commit/c3d7a1fdf65ecb76c0241dd6e5a018206c1eacb0))

## [2.94.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.93.0...v2.94.0) (2026-11-28)


### Features

* **hermes_agent:** start every soul with the shared base and retain a memory file before it moves ([#2994](https://github.com/dryvist/ansible-proxmox-ai/issues/2994)) ([315148e](https://github.com/dryvist/ansible-proxmox-ai/commit/315148eede83b27622d8929e0aa4e4c32176326d))

## [2.93.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.92.0...v2.93.0) (2026-11-28)


### Features

* **hermes_ui_docker:** add an optional fleet board service ([#2988](https://github.com/dryvist/ansible-proxmox-ai/issues/2988)) ([6775747](https://github.com/dryvist/ansible-proxmox-ai/commit/67757470d13c797582d178e2b59235054e1196b7))

## [2.92.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.91.0...v2.92.0) (2026-11-28)


### Features

* **hermes_agent:** set a conventions-only retain rule and a two-tool list on each tracker bank ([#2980](https://github.com/dryvist/ansible-proxmox-ai/issues/2980)) ([53225b2](https://github.com/dryvist/ansible-proxmox-ai/commit/53225b223d573e88fcc0af48681b4c089653c8f8))

## [2.91.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.90.3...v2.91.0) (2026-11-28)


### Features

* **hermes_agent:** turn built-in memory off and move old memory files aside ([#2977](https://github.com/dryvist/ansible-proxmox-ai/issues/2977)) ([08a625f](https://github.com/dryvist/ansible-proxmox-ai/commit/08a625f3e0589454b99e05e1636e6faa7ae10fb3))

## [2.90.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.90.2...v2.90.3) (2026-11-28)


### Bug Fixes

* **hermes_agent:** pin clerk souls to the current prompt pack commit ([#2973](https://github.com/dryvist/ansible-proxmox-ai/issues/2973)) ([6c7544b](https://github.com/dryvist/ansible-proxmox-ai/commit/6c7544bcacbe7e0b0a66f034e383b73d6fac7599))

## [2.90.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.90.1...v2.90.2) (2026-11-28)


### Bug Fixes

* **inventory:** keep the youtrack-clerk and zammad-clerk profiles off until their tool tiers register ([#2968](https://github.com/dryvist/ansible-proxmox-ai/issues/2968)) ([c247b16](https://github.com/dryvist/ansible-proxmox-ai/commit/c247b16db3e3eb26caa317bb55fe2355014fb8b0))

## [2.90.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.90.0...v2.90.1) (2026-11-27)


### Bug Fixes

* **hermes_agent:** render one tools block in locked profile config ([#2965](https://github.com/dryvist/ansible-proxmox-ai/issues/2965)) ([73ce16c](https://github.com/dryvist/ansible-proxmox-ai/commit/73ce16c50fe48eca910a3696803885e44efd548f))

## [2.90.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.89.1...v2.90.0) (2026-11-27)


### Features

* **inventory:** enable the youtrack-clerk and zammad-clerk profiles and their router publications ([#2946](https://github.com/dryvist/ansible-proxmox-ai/issues/2946)) ([df68ed5](https://github.com/dryvist/ansible-proxmox-ai/commit/df68ed5be4fa75c9cafc13dcc3377d98bb05b89d))

## [2.89.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.89.0...v2.89.1) (2026-11-27)


### Bug Fixes

* **llm_router:** a locked profile holds its tier over a same-named roster entry ([#2960](https://github.com/dryvist/ansible-proxmox-ai/issues/2960)) ([ce41201](https://github.com/dryvist/ansible-proxmox-ai/commit/ce41201bc60ab0b3e0b040b17f4ec1fb940e3834))

## [2.89.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.88.0...v2.89.0) (2026-11-27)


### Features

* **hermes_agent:** read tracker clerk souls from the pinned prompt pack ([#2941](https://github.com/dryvist/ansible-proxmox-ai/issues/2941)) ([871570f](https://github.com/dryvist/ansible-proxmox-ai/commit/871570f2bfbd4bfd78c5a6cbf12385014a8d7d16))
* **inventory:** enable the vikunja-clerk profile and its router publication ([#2938](https://github.com/dryvist/ansible-proxmox-ai/issues/2938)) ([664a1fb](https://github.com/dryvist/ansible-proxmox-ai/commit/664a1fbcf8ad904e914a4d1ed53ec1e5140cc783))
* **llm_router:** add a dedicated vikunja-clerk MCP tier ([#2929](https://github.com/dryvist/ansible-proxmox-ai/issues/2929)) ([554e54c](https://github.com/dryvist/ansible-proxmox-ai/commit/554e54cfe595aaf2897f6708e9039b568777b0e9))
* **llm_router:** let the workstation proxy key call locked agent models ([#2947](https://github.com/dryvist/ansible-proxmox-ai/issues/2947)) ([fc8061f](https://github.com/dryvist/ansible-proxmox-ai/commit/fc8061f677eb332d078f600f3c35099b7622820e))


### Bug Fixes

* **hermes_agent:** probe root cron jobs and skip egress prep in probe mode ([#2927](https://github.com/dryvist/ansible-proxmox-ai/issues/2927)) ([179eaba](https://github.com/dryvist/ansible-proxmox-ai/commit/179eaba781e89144c90a62c7ec1bce2a7ae76042))
* **llm_router:** exempt locked-profile agent models from registry parity ([#2948](https://github.com/dryvist/ansible-proxmox-ai/issues/2948)) ([85f2271](https://github.com/dryvist/ansible-proxmox-ai/commit/85f227145fb81573d95bd0ee90ddccf46c7136c1))
* **renovate:** keep the seven-day hold on LiteLLM releases ([#2939](https://github.com/dryvist/ansible-proxmox-ai/issues/2939)) ([008b6b0](https://github.com/dryvist/ansible-proxmox-ai/commit/008b6b0421c189fe389bf48a924d596cbb183e08))

## [2.88.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.87.0...v2.88.0) (2026-11-27)


### Features

* **agent:** zcode run j-2ca9b349b6db5fc5 ([b88b9d0](https://github.com/dryvist/ansible-proxmox-ai/commit/b88b9d0c1e880e6fc384f642f564a4c58b2edc4d))

## [2.87.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.86.0...v2.87.0) (2026-11-27)


### Features

* **hermes_agent:** give locked tracker clerks their own memory banks ([#2930](https://github.com/dryvist/ansible-proxmox-ai/issues/2930)) ([6a9ff4e](https://github.com/dryvist/ansible-proxmox-ai/commit/6a9ff4e6d67957ea691ea3995d7aa2067b2f3fae))

## [2.86.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.85.0...v2.86.0) (2026-11-27)


### Features

* **llm_router:** limit the youtrack-write tier to clerk v1 tools ([#2919](https://github.com/dryvist/ansible-proxmox-ai/issues/2919)) ([08b48cc](https://github.com/dryvist/ansible-proxmox-ai/commit/08b48ccac8ef311ae4702a1914e31e6484011809))


### Bug Fixes

* **llm_router:** state the label limit in present terms ([9cff506](https://github.com/dryvist/ansible-proxmox-ai/commit/9cff5067a56bd1a86c935f484aa16484aa972d88))
* **llm_router:** state the metric label limit in present terms ([#2922](https://github.com/dryvist/ansible-proxmox-ai/issues/2922)) ([9cff506](https://github.com/dryvist/ansible-proxmox-ai/commit/9cff5067a56bd1a86c935f484aa16484aa972d88))
* **llm_router:** stop rendering Hermes job tags as Prometheus labels ([#2918](https://github.com/dryvist/ansible-proxmox-ai/issues/2918)) ([ff890ed](https://github.com/dryvist/ansible-proxmox-ai/commit/ff890ed878ec84c23d89c3f5c791b460d22d6100))

## [2.85.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.84.2...v2.85.0) (2026-11-27)


### Features

* **agent:** opencode-qwen run j-4d00c8d5be194a1d ([f45a26f](https://github.com/dryvist/ansible-proxmox-ai/commit/f45a26f4e9764f85d07ac85edf5a32775d9d970a))


### Bug Fixes

* **ci:** list every router contract playbook in the shard weights ([#2903](https://github.com/dryvist/ansible-proxmox-ai/issues/2903)) ([f45a26f](https://github.com/dryvist/ansible-proxmox-ai/commit/f45a26f4e9764f85d07ac85edf5a32775d9d970a))

## [2.84.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.84.1...v2.84.2) (2026-11-27)


### Bug Fixes

* **hermes_agent:** stop the test from pinning Hermes release values ([#2915](https://github.com/dryvist/ansible-proxmox-ai/issues/2915)) ([12ce14e](https://github.com/dryvist/ansible-proxmox-ai/commit/12ce14e81ed3c2a10fa293881a9cc09d2a9c2933))

## [2.84.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.84.0...v2.84.1) (2026-11-27)


### Bug Fixes

* **llm_router:** keep Claude models out of fallback chains ([#2910](https://github.com/dryvist/ansible-proxmox-ai/issues/2910)) ([501d339](https://github.com/dryvist/ansible-proxmox-ai/commit/501d3396d909327cae327804ad95cb1e69c1d273))

## [2.84.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.83.3...v2.84.0) (2026-11-26)


### Features

* **hermes_agent:** prune stored sessions after 90 days ([#2904](https://github.com/dryvist/ansible-proxmox-ai/issues/2904)) ([144a66f](https://github.com/dryvist/ansible-proxmox-ai/commit/144a66fdcb4c0b6a9ee62c5ed287cdd635c06fdb))

## [2.83.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.83.2...v2.83.3) (2026-11-26)


### Bug Fixes

* **agentgateway_docker:** reach Splunk MCP through the management proxy ([#2902](https://github.com/dryvist/ansible-proxmox-ai/issues/2902)) ([9fe5705](https://github.com/dryvist/ansible-proxmox-ai/commit/9fe57055a25b39e06c13dc91a88cf74322b59889))

## [2.83.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.83.1...v2.83.2) (2026-11-26)


### Bug Fixes

* **hermes_agent:** resolve the runtime uid in every component run ([#2899](https://github.com/dryvist/ansible-proxmox-ai/issues/2899)) ([6c850f3](https://github.com/dryvist/ansible-proxmox-ai/commit/6c850f3691454bb00cc789f452b1e02c34c56105))

## [2.83.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.83.0...v2.83.1) (2026-11-26)


### Bug Fixes

* **hermes_agent:** verify bun against the release's SHASUMS256.txt ([#2895](https://github.com/dryvist/ansible-proxmox-ai/issues/2895)) ([83d9435](https://github.com/dryvist/ansible-proxmox-ai/commit/83d94357f2b6d1672334b9a4d381ad6f98a2d34c))

## [2.83.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.82.1...v2.83.0) (2026-11-26)


### Features

* **llm_router:** add a switched-off Semaphore converge agent ([#2856](https://github.com/dryvist/ansible-proxmox-ai/issues/2856)) ([1229fe6](https://github.com/dryvist/ansible-proxmox-ai/commit/1229fe6711e4059fbc6d21945962414b166e8c33))

## [2.82.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.82.0...v2.82.1) (2026-11-26)


### Bug Fixes

* **hermes_agent:** derive the small lane in the cron routing test from the registry ([#2884](https://github.com/dryvist/ansible-proxmox-ai/issues/2884)) ([04be211](https://github.com/dryvist/ansible-proxmox-ai/commit/04be21103b7ef1969a454f67e29c720b33c61e8f))
* **hermes_agent:** keep service-pulse on the fleet cron model ([#2887](https://github.com/dryvist/ansible-proxmox-ai/issues/2887)) ([5912098](https://github.com/dryvist/ansible-proxmox-ai/commit/591209847d1f4fc228d55092a4590ff34e58803e))

## [2.82.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.81.0...v2.82.0) (2026-11-26)


### Features

* **hermes_agent:** run a daily stale-work digest on the orchestrator profile ([#2881](https://github.com/dryvist/ansible-proxmox-ai/issues/2881)) ([a6d2ab7](https://github.com/dryvist/ansible-proxmox-ai/commit/a6d2ab7b8d6ae5bbcfdf9ee83f8b30724003b798))
* **hermes_agent:** run the light crons on the small lane ([#2873](https://github.com/dryvist/ansible-proxmox-ai/issues/2873)) ([f513f66](https://github.com/dryvist/ansible-proxmox-ai/commit/f513f66f042c36d872ff601e7f8d09708d5fbaf2))

## [2.81.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.80.1...v2.81.0) (2026-11-26)


### Features

* **hermes_agent:** add Vikunja backlog review and session follow-up crons ([#2862](https://github.com/dryvist/ansible-proxmox-ai/issues/2862)) ([c8bac2d](https://github.com/dryvist/ansible-proxmox-ai/commit/c8bac2dd53824feaf5829e8995cc3c86bfabe82c))

## [2.80.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.80.0...v2.80.1) (2026-11-26)


### Bug Fixes

* **hermes_agent:** retire the goal judge timeout patch and list the remaining patches ([#2863](https://github.com/dryvist/ansible-proxmox-ai/issues/2863)) ([a58d57b](https://github.com/dryvist/ansible-proxmox-ai/commit/a58d57b2e797b5869bb30f3d59c03c902e9a05ad))

## [2.80.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.79.0...v2.80.0) (2026-11-26)


### Features

* **llm_model_campaign:** pin the benchmark revision that adds the gbench nightly recipe ([#2866](https://github.com/dryvist/ansible-proxmox-ai/issues/2866)) ([6ee31ee](https://github.com/dryvist/ansible-proxmox-ai/commit/6ee31ee73877d034d697745db110c8c2b6aae93c))

## [2.79.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.78.0...v2.79.0) (2026-11-25)


### Features

* **langfuse_docker:** expire blob storage logs after 90 days ([12a7a7a](https://github.com/dryvist/ansible-proxmox-ai/commit/12a7a7ac783471dccc0c9a779b96c2ae8abcfb56))
* **langfuse_docker:** expire blob-storage file-log rows after 90 days ([#2857](https://github.com/dryvist/ansible-proxmox-ai/issues/2857)) ([12a7a7a](https://github.com/dryvist/ansible-proxmox-ai/commit/12a7a7ac783471dccc0c9a779b96c2ae8abcfb56))

## [2.78.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.77.0...v2.78.0) (2026-11-25)


### Features

* **llm_router:** add a large role for the Hermes reasoning crons ([#2612](https://github.com/dryvist/ansible-proxmox-ai/issues/2612)) ([4bd4e5d](https://github.com/dryvist/ansible-proxmox-ai/commit/4bd4e5d282a3c6e6f6ae9dcfa942603ff4f6d0ac))

## [2.77.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.76.0...v2.77.0) (2026-11-25)


### Features

* **agent:** autonomous zcode run j-6e4b372205d9570a ([#2498](https://github.com/dryvist/ansible-proxmox-ai/issues/2498)) ([3d39715](https://github.com/dryvist/ansible-proxmox-ai/commit/3d39715e1f7cacd4752a18adc610c1557d5f006c))


### Bug Fixes

* **llm_router:** source the agent-quota bearer from the secret store and gate its route ([#2849](https://github.com/dryvist/ansible-proxmox-ai/issues/2849)) ([c8c1afb](https://github.com/dryvist/ansible-proxmox-ai/commit/c8c1afbd07f1afd9ad3df943122c11c803eb7a08))

## [2.76.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.75.4...v2.76.0) (2026-11-25)


### Features

* **dify_docker:** check free space before pulling images ([#2755](https://github.com/dryvist/ansible-proxmox-ai/issues/2755)) ([23ed3ff](https://github.com/dryvist/ansible-proxmox-ai/commit/23ed3ffc11bbb610c291bdaa738e9199c5a28dbd))

## [2.75.4](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.75.3...v2.75.4) (2026-11-25)


### Performance

* **hermes_agent:** reconcile the direct crons in one pass ([#2844](https://github.com/dryvist/ansible-proxmox-ai/issues/2844)) ([4972030](https://github.com/dryvist/ansible-proxmox-ai/commit/49720309cf4a4f587ef11ddf0b837af0b501f66c))

## [2.75.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.75.2...v2.75.3) (2026-11-25)


### Bug Fixes

* **hermes:** hold each Splunk issue to a 4h critical / 24h routine repeat floor ([#2803](https://github.com/dryvist/ansible-proxmox-ai/issues/2803)) ([38c74b7](https://github.com/dryvist/ansible-proxmox-ai/commit/38c74b728399684224efca0a5c89d95caa2422dd))

## [2.75.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.75.1...v2.75.2) (2026-11-25)


### Bug Fixes

* **hermes_agent:** drop code_execution from the cron toolsets ([#2675](https://github.com/dryvist/ansible-proxmox-ai/issues/2675)) ([b4a9734](https://github.com/dryvist/ansible-proxmox-ai/commit/b4a9734101cd6a13803df35e4b00895aa6a53eec))

## [2.75.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.75.0...v2.75.1) (2026-11-25)


### Bug Fixes

* **hermes_agent:** keep narrow tag runs working on isolated guests ([#2837](https://github.com/dryvist/ansible-proxmox-ai/issues/2837)) ([5f5e8fe](https://github.com/dryvist/ansible-proxmox-ai/commit/5f5e8fe386a667cac4b32015015126d14c62951f))

## [2.75.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.74.0...v2.75.0) (2026-11-25)


### Features

* **llm_router:** let a locked Hermes profile hold an app-agent tier ([#2834](https://github.com/dryvist/ansible-proxmox-ai/issues/2834)) ([291e8cc](https://github.com/dryvist/ansible-proxmox-ai/commit/291e8cca7a197f86472e84c1f7fd4a6bbeb52b26))

## [2.74.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.73.0...v2.74.0) (2026-11-25)


### Features

* **hermes_agent:** locked clerk profiles published as router agent models ([#2830](https://github.com/dryvist/ansible-proxmox-ai/issues/2830)) ([13507f8](https://github.com/dryvist/ansible-proxmox-ai/commit/13507f86076ddc81968632df4997107f079b45bc))

## [2.73.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.72.7...v2.73.0) (2026-11-24)


### Features

* **benchmark-run:** add optional gbench text-only and stress controls ([#2825](https://github.com/dryvist/ansible-proxmox-ai/issues/2825)) ([edc70f8](https://github.com/dryvist/ansible-proxmox-ai/commit/edc70f8ae2802b25b34f65523c348eb5b168535b))

## [2.72.7](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.72.6...v2.72.7) (2026-11-24)


### Bug Fixes

* **agent_exec:** skip the venv and verify tasks in check mode ([#2787](https://github.com/dryvist/ansible-proxmox-ai/issues/2787)) ([da6d88a](https://github.com/dryvist/ansible-proxmox-ai/commit/da6d88aa86f566ed9658032ae6e20f87d21bfc02))

## [2.72.6](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.72.5...v2.72.6) (2026-11-24)


### Bug Fixes

* **llm_gpu_serving:** pin audio.cpp to the newest build Debian 13 can load ([#2820](https://github.com/dryvist/ansible-proxmox-ai/issues/2820)) ([4a748f2](https://github.com/dryvist/ansible-proxmox-ai/commit/4a748f22e7bd4204cc73c144aa619c7c8fd79d7f))

## [2.72.5](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.72.4...v2.72.5) (2026-11-24)


### Bug Fixes

* **llm_gpu_serving:** run audio.cpp on its portable Vulkan build ([#2817](https://github.com/dryvist/ansible-proxmox-ai/issues/2817)) ([b2cfe33](https://github.com/dryvist/ansible-proxmox-ai/commit/b2cfe3327686d9f1c1db7aa98e5594db7b1778bc))

## [2.72.4](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.72.3...v2.72.4) (2026-11-24)


### Bug Fixes

* **llm_gpu_serving:** serve audio.cpp on the GPU under the router's model ids ([#2814](https://github.com/dryvist/ansible-proxmox-ai/issues/2814)) ([3ce1042](https://github.com/dryvist/ansible-proxmox-ai/commit/3ce1042db12381baca1579e6ae4d31481dfef35f))

## [2.72.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.72.2...v2.72.3) (2026-11-24)


### Bug Fixes

* **llm_gpu_serving:** install the NCCL runtime the audio.cpp CUDA server links ([#2810](https://github.com/dryvist/ansible-proxmox-ai/issues/2810)) ([c8a47fe](https://github.com/dryvist/ansible-proxmox-ai/commit/c8a47fe56c3c91ef61f92944fcd48e9165f3e163))

## [2.72.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.72.1...v2.72.2) (2026-11-23)


### Bug Fixes

* **llm_gpu_serving:** keep the co-resident path off the active profile unit ([#2806](https://github.com/dryvist/ansible-proxmox-ai/issues/2806)) ([d93437e](https://github.com/dryvist/ansible-proxmox-ai/commit/d93437e43b2ac24b1358b215f74f1ccfa3b2bfa3))

## [2.72.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.72.0...v2.72.1) (2026-11-23)


### Bug Fixes

* **inventory:** keep the GPU serving cache writable on the NVIDIA llama.cpp guest ([#2801](https://github.com/dryvist/ansible-proxmox-ai/issues/2801)) ([2a19fff](https://github.com/dryvist/ansible-proxmox-ai/commit/2a19fffd7db93eb679862415d827a25c300d8a95))
* **llm_gpu_serving:** let a co-resident download run beside named GPU processes ([#2802](https://github.com/dryvist/ansible-proxmox-ai/issues/2802)) ([687cdf0](https://github.com/dryvist/ansible-proxmox-ai/commit/687cdf0e9760275fae88b10fb2e8c6a78abdda58))

## [2.72.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.71.0...v2.72.0) (2026-11-23)


### Features

* **llm_gpu_serving:** serve co-resident speech beside llama.cpp on the NVIDIA guest ([#2791](https://github.com/dryvist/ansible-proxmox-ai/issues/2791)) ([2590b78](https://github.com/dryvist/ansible-proxmox-ai/commit/2590b7806dd9cd6120ca30d0f50e6752d30498ba))

## [2.71.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.70.0...v2.71.0) (2026-11-23)


### Features

* **benchmark-run:** add gbench runner suites ([#2796](https://github.com/dryvist/ansible-proxmox-ai/issues/2796)) ([c31bb49](https://github.com/dryvist/ansible-proxmox-ai/commit/c31bb490742269643dbec62e54c6a67d8fdb80a7))

## [2.70.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.69.8...v2.70.0) (2026-11-23)


### Features

* **campaign:** support gbench recipes in llm-model-campaign ([#2793](https://github.com/dryvist/ansible-proxmox-ai/issues/2793)) ([7bc7b2c](https://github.com/dryvist/ansible-proxmox-ai/commit/7bc7b2c0d9beab114a4d427646e35574a9d7407b))

## [2.69.8](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.69.7...v2.69.8) (2026-11-23)


### Bug Fixes

* **llm_router:** add member keys' direct and speech routes to their team allowlist ([#2777](https://github.com/dryvist/ansible-proxmox-ai/issues/2777)) ([72b3aa8](https://github.com/dryvist/ansible-proxmox-ai/commit/72b3aa84483331b03efe28fa889d9872f9a185a2))

## [2.69.7](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.69.6...v2.69.7) (2026-11-23)


### Bug Fixes

* **llm_router:** let the workstation key call the direct chat and speech routes ([#2772](https://github.com/dryvist/ansible-proxmox-ai/issues/2772)) ([a4aef6c](https://github.com/dryvist/ansible-proxmox-ai/commit/a4aef6c441b643c344f78fcbac640fa0c3374819))

## [2.69.6](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.69.5...v2.69.6) (2026-11-23)


### Bug Fixes

* **llm-models:** route the 4080 small lane by the model id llama.cpp serves ([#2767](https://github.com/dryvist/ansible-proxmox-ai/issues/2767)) ([25539eb](https://github.com/dryvist/ansible-proxmox-ai/commit/25539eb46deeb39a7889a40da467b4eb399d4f40))

## [2.69.5](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.69.4...v2.69.5) (2026-11-23)


### Bug Fixes

* **dify_docker:** zammad-triage token path names the KV mount ([#2752](https://github.com/dryvist/ansible-proxmox-ai/issues/2752)) ([8960a9e](https://github.com/dryvist/ansible-proxmox-ai/commit/8960a9ea6c2ab2c420111f82383f448f5d0baafa))

## [2.69.4](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.69.3...v2.69.4) (2026-11-23)


### Bug Fixes

* **llm_router:** disable go-longcat-2.0, which the provider no longer lists ([#2759](https://github.com/dryvist/ansible-proxmox-ai/issues/2759)) ([8f92cc2](https://github.com/dryvist/ansible-proxmox-ai/commit/8f92cc2f02b8e320ef15b35b272dad5df8fe5139))

## [2.69.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.69.2...v2.69.3) (2026-11-23)


### Bug Fixes

* **llama_cpp:** accept an already-running model in the residency load ([#2756](https://github.com/dryvist/ansible-proxmox-ai/issues/2756)) ([f89a654](https://github.com/dryvist/ansible-proxmox-ai/commit/f89a654f5c97e7b2a6fa84dfba189d0756b2819c))

## [2.69.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.69.1...v2.69.2) (2026-11-23)


### Bug Fixes

* **dify_docker:** optional declared variables; tracker key sources ([#2700](https://github.com/dryvist/ansible-proxmox-ai/issues/2700)) ([98a1f5b](https://github.com/dryvist/ansible-proxmox-ai/commit/98a1f5bbed1390f74cdbaa7ec7417ff5fa9ab5aa))

## [2.69.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.69.0...v2.69.1) (2026-11-23)


### Bug Fixes

* **nvidia_gpu_guest:** skip the DCGM exporter file when the pinned version is installed ([#2748](https://github.com/dryvist/ansible-proxmox-ai/issues/2748)) ([d88f445](https://github.com/dryvist/ansible-proxmox-ai/commit/d88f44523a06c558fc833927b6388fb2d59acb15))

## [2.69.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.68.1...v2.69.0) (2026-11-23)


### Features

* **llm-gpu-serving:** serve MiMo 9B and speech models on the light GPU lane ([#2740](https://github.com/dryvist/ansible-proxmox-ai/issues/2740)) ([72a7510](https://github.com/dryvist/ansible-proxmox-ai/commit/72a7510e2c5dc1c7a18efba6a876e195d4f40874))

## [2.68.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.68.0...v2.68.1) (2026-11-23)


### Bug Fixes

* **dify_docker:** return the stack to 1.19.0 ([#2735](https://github.com/dryvist/ansible-proxmox-ai/issues/2735)) ([9557cbc](https://github.com/dryvist/ansible-proxmox-ai/commit/9557cbc536a151cc0d1a527132ecb4943d068798))

## [2.68.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.67.2...v2.68.0) (2026-11-23)


### Features

* **dify_docker:** pin the stack to Dify 1.20.0 ([#2727](https://github.com/dryvist/ansible-proxmox-ai/issues/2727)) ([acdae4e](https://github.com/dryvist/ansible-proxmox-ai/commit/acdae4e68d4093cd2cf0cce7caf0492502de2fda))

## [2.67.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.67.1...v2.67.2) (2026-11-23)


### Bug Fixes

* **dify_docker:** tracker app credentials from each app's own leaf and AppRole ([#2696](https://github.com/dryvist/ansible-proxmox-ai/issues/2696)) ([f338c6d](https://github.com/dryvist/ansible-proxmox-ai/commit/f338c6dcc5ae28f515bd63861c77285d8a42c2fb))

## [2.67.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.67.0...v2.67.1) (2026-11-23)


### Bug Fixes

* **dify_docker:** pin the agent DSL catalog to ai-llm-prompts v1.134.2 ([#2721](https://github.com/dryvist/ansible-proxmox-ai/issues/2721)) ([4a8a2b4](https://github.com/dryvist/ansible-proxmox-ai/commit/4a8a2b4f5e2758c0d264da20d329a985aa03b720))
* **renovate:** hold LiteLLM updates for 7 days ([#2705](https://github.com/dryvist/ansible-proxmox-ai/issues/2705)) ([960022a](https://github.com/dryvist/ansible-proxmox-ai/commit/960022a966223265bc53996cac9804378f28927a))

## [2.67.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.66.9...v2.67.0) (2026-11-22)


### Features

* **hermes_agent:** read the vikunja-task webhook secret from the apps domain ([#2651](https://github.com/dryvist/ansible-proxmox-ai/issues/2651)) ([70af42f](https://github.com/dryvist/ansible-proxmox-ai/commit/70af42f6096f9baa90e6a4fb6f3bf2421cd61bac))

## [2.66.9](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.66.8...v2.66.9) (2026-11-22)


### Bug Fixes

* **llm_router:** mark a tagged key local-route when it names a role with only local members ([#2712](https://github.com/dryvist/ansible-proxmox-ai/issues/2712)) ([ae28a9d](https://github.com/dryvist/ansible-proxmox-ai/commit/ae28a9df5a2af0aaf0e19a54c8705eed1b0542ef))

## [2.66.8](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.66.7...v2.66.8) (2026-11-22)


### Bug Fixes

* **llm_router:** render every role fallback ladder from Git and sync it on each converge ([#2710](https://github.com/dryvist/ansible-proxmox-ai/issues/2710)) ([dbc2e49](https://github.com/dryvist/ansible-proxmox-ai/commit/dbc2e494ee23413176121e46c885e403690709f7))

## [2.66.7](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.66.6...v2.66.7) (2026-11-22)


### Bug Fixes

* **renovate:** hold LiteLLM updates for seven days ([#2706](https://github.com/dryvist/ansible-proxmox-ai/issues/2706)) ([28f2709](https://github.com/dryvist/ansible-proxmox-ai/commit/28f2709e734ca73b6d20d2b96fcbed61fdeddbe0))

## [2.66.6](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.66.5...v2.66.6) (2026-11-21)


### Bug Fixes

* **dify_docker:** pin the agent DSL catalog to ai-llm-prompts v1.129.0 ([#2702](https://github.com/dryvist/ansible-proxmox-ai/issues/2702)) ([70902e3](https://github.com/dryvist/ansible-proxmox-ai/commit/70902e3ca41ae2203b781a02e9eb5e5584e1ab43))

## [2.66.5](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.66.4...v2.66.5) (2026-11-21)


### Bug Fixes

* **dify_docker:** pin the agent DSL catalog to ai-llm-prompts v1.128.1 ([#2693](https://github.com/dryvist/ansible-proxmox-ai/issues/2693)) ([617d393](https://github.com/dryvist/ansible-proxmox-ai/commit/617d3932627eb21494c7cf22e2d367fda1f65d8c))

## [2.66.4](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.66.3...v2.66.4) (2026-11-21)


### Bug Fixes

* **dify_docker:** declare the triage apps environment variables with inert defaults ([#2690](https://github.com/dryvist/ansible-proxmox-ai/issues/2690)) ([cfd1395](https://github.com/dryvist/ansible-proxmox-ai/commit/cfd139524ddfe2aa6184a1b3c79057800273a5b7))
* **dify_docker:** declare the triage apps' environment variables with inert defaults ([cfd1395](https://github.com/dryvist/ansible-proxmox-ai/commit/cfd139524ddfe2aa6184a1b3c79057800273a5b7))

## [2.66.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.66.2...v2.66.3) (2026-11-21)


### Bug Fixes

* **dify_docker:** pin the agent DSL catalog to ai-llm-prompts v1.128.0 ([#2687](https://github.com/dryvist/ansible-proxmox-ai/issues/2687)) ([8fc663d](https://github.com/dryvist/ansible-proxmox-ai/commit/8fc663d1d71046b9be0ebfc8e8f060f5a6ab8e2a))

## [2.66.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.66.1...v2.66.2) (2026-11-21)


### Bug Fixes

* **dify_docker:** map the vikunja-triage MCP provider placeholder ([#2684](https://github.com/dryvist/ansible-proxmox-ai/issues/2684)) ([c5b1ea2](https://github.com/dryvist/ansible-proxmox-ai/commit/c5b1ea27654c6a810411cad69f8265d6ac383549))

## [2.66.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.66.0...v2.66.1) (2026-11-21)


### Bug Fixes

* **llm_router:** keep the github-actions key on local models only ([#2677](https://github.com/dryvist/ansible-proxmox-ai/issues/2677)) ([d6eff0f](https://github.com/dryvist/ansible-proxmox-ai/commit/d6eff0fbf8139c9f672db4caa82d3b5ab03e181a))

## [2.66.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.65.1...v2.66.0) (2026-11-21)


### Features

* **dify_docker:** pin the stack to Dify 1.19.0 with the Compose preflight and dump check ([#2676](https://github.com/dryvist/ansible-proxmox-ai/issues/2676)) ([1422aaa](https://github.com/dryvist/ansible-proxmox-ai/commit/1422aaa0d0d502d6c864bce7106ed15b33676d6e))

## [2.65.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.65.0...v2.65.1) (2026-11-21)


### Bug Fixes

* **drawio:** select configuration by active inventory groups ([#2649](https://github.com/dryvist/ansible-proxmox-ai/issues/2649)) ([179f77e](https://github.com/dryvist/ansible-proxmox-ai/commit/179f77efe883d42ab0fdfc3df7267263b8607783))

## [2.65.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.64.3...v2.65.0) (2026-11-21)


### Features

* **dify:** declare the Vikunja clerk project policy variables ([#2668](https://github.com/dryvist/ansible-proxmox-ai/issues/2668)) ([87ff8b0](https://github.com/dryvist/ansible-proxmox-ai/commit/87ff8b0ecada1eba6d64897d0ed46a61318dc8ff))

## [2.64.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.64.2...v2.64.3) (2026-11-21)


### Bug Fixes

* **agentgateway_docker:** allow the portless compose name on the Vikunja clerk sidecar ([#2665](https://github.com/dryvist/ansible-proxmox-ai/issues/2665)) ([ea9b961](https://github.com/dryvist/ansible-proxmox-ai/commit/ea9b9610adf32d6c2dfc8b69be5d8ea9c5021b0d))

## [2.64.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.64.1...v2.64.2) (2026-11-21)


### Bug Fixes

* **hermes_agent:** apply the isolated posture to every hermes-isolated identity ([#2662](https://github.com/dryvist/ansible-proxmox-ai/issues/2662)) ([f1e479f](https://github.com/dryvist/ansible-proxmox-ai/commit/f1e479fe537018df2be02ad61b4a1cac72b92b29))

## [2.64.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.64.0...v2.64.1) (2026-11-21)


### Bug Fixes

* **agentgateway_docker:** allow the public MCP host on the Vikunja clerk sidecar ([#2658](https://github.com/dryvist/ansible-proxmox-ai/issues/2658)) ([b29dd37](https://github.com/dryvist/ansible-proxmox-ai/commit/b29dd37d6ffcdb457d779818e30dfdfec25a40be))

## [2.64.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.63.2...v2.64.0) (2026-11-21)


### Features

* **agentgateway_docker:** publish the Crawl4AI page-reader MCP route ([#2642](https://github.com/dryvist/ansible-proxmox-ai/issues/2642)) ([39fa67e](https://github.com/dryvist/ansible-proxmox-ai/commit/39fa67ec4b467f7bed2ee3f6d907c08ab9d30a49))

## [2.63.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.63.1...v2.63.2) (2026-11-21)


### Bug Fixes

* **dify_docker:** apply config changes first; reconnect an MCP provider without its tool ([#2654](https://github.com/dryvist/ansible-proxmox-ai/issues/2654)) ([b9fb6c2](https://github.com/dryvist/ansible-proxmox-ai/commit/b9fb6c275f022cf979c293513417467512209281))
* **renovate:** hold litellm at 1.106.9 ([#2648](https://github.com/dryvist/ansible-proxmox-ai/issues/2648)) ([febfc58](https://github.com/dryvist/ansible-proxmox-ai/commit/febfc582ad1800a3fa6552ab7924b388c8f8bc83))

## [2.63.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.63.0...v2.63.1) (2026-11-21)


### Bug Fixes

* **dify_docker:** allow SSRF proxy CONNECT to declared MCP provider hosts ([64b6d2a](https://github.com/dryvist/ansible-proxmox-ai/commit/64b6d2a5fb0038e4ff7f6b9322fbe1dc82362f6c))
* **dify_docker:** squid allow for declared MCP provider hosts ([#2650](https://github.com/dryvist/ansible-proxmox-ai/issues/2650)) ([64b6d2a](https://github.com/dryvist/ansible-proxmox-ai/commit/64b6d2a5fb0038e4ff7f6b9322fbe1dc82362f6c))

## [2.63.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.62.0...v2.63.0) (2026-11-21)


### Features

* **llm_router:** turn on the vikunja-pm profile key ([#2631](https://github.com/dryvist/ansible-proxmox-ai/issues/2631)) ([fa2a3b0](https://github.com/dryvist/ansible-proxmox-ai/commit/fa2a3b061c9ffd084fb91faf6475fd51767914e9))

## [2.62.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.61.2...v2.62.0) (2026-11-21)


### Features

* **agentgateway:** add roster-derived A2A targets beside the static ones ([#2639](https://github.com/dryvist/ansible-proxmox-ai/issues/2639)) ([319e300](https://github.com/dryvist/ansible-proxmox-ai/commit/319e300a943cf8757421ef56f7e4003b9fd2d4e4))
* **hermes_agent:** give the vikunja-task route its own secret ([#2636](https://github.com/dryvist/ansible-proxmox-ai/issues/2636)) ([d6c6714](https://github.com/dryvist/ansible-proxmox-ai/commit/d6c67147a9f22c0ba315dcd6490f5b832b2c9316))


### Bug Fixes

* **dify_docker:** fail when a private app is named for MCP publishing without its token ([#2640](https://github.com/dryvist/ansible-proxmox-ai/issues/2640)) ([eddf2a7](https://github.com/dryvist/ansible-proxmox-ai/commit/eddf2a72196eebc4f98d840c7934c52005ab584e))

## [2.61.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.61.1...v2.61.2) (2026-11-21)


### Bug Fixes

* **llm-router:** add member-key role names to priority team allowlists ([#2634](https://github.com/dryvist/ansible-proxmox-ai/issues/2634)) ([8c8bbfa](https://github.com/dryvist/ansible-proxmox-ai/commit/8c8bbfafb29b9da109b1d78705a7560b7eacc91f))

## [2.61.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.61.0...v2.61.1) (2026-11-21)


### Bug Fixes

* **deps:** point ai-llm-prompts references at jpe-ai-agents ([#2635](https://github.com/dryvist/ansible-proxmox-ai/issues/2635)) ([8459b2c](https://github.com/dryvist/ansible-proxmox-ai/commit/8459b2c3e54ea25396b4821592e870869cf95618))

## [2.61.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.60.3...v2.61.0) (2026-11-21)


### Features

* **agentgateway:** validate the rendered config with the pinned image before it lands ([#2608](https://github.com/dryvist/ansible-proxmox-ai/issues/2608)) ([b36cec3](https://github.com/dryvist/ansible-proxmox-ai/commit/b36cec3a97bbefaadff9b27fd0a73e3ba796e36d))
* **agents:** relay signed task webhooks through the gateway to a profile webhook route ([#2617](https://github.com/dryvist/ansible-proxmox-ai/issues/2617)) ([e15d2dd](https://github.com/dryvist/ansible-proxmox-ai/commit/e15d2dd144d214ed5457e33bd1a4bd9db8d17944))

## [2.60.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.60.2...v2.60.3) (2026-11-20)


### Bug Fixes

* **llm-router:** disable the service's startup schema update ([#2627](https://github.com/dryvist/ansible-proxmox-ai/issues/2627)) ([fc909f8](https://github.com/dryvist/ansible-proxmox-ai/commit/fc909f82e1e08d3e4d03ac0ed3924411b3d25d17))

## [2.60.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.60.1...v2.60.2) (2026-11-20)


### Bug Fixes

* **llm_router:** migrate the schema forward with prisma migrate deploy ([#2620](https://github.com/dryvist/ansible-proxmox-ai/issues/2620)) ([cddd07f](https://github.com/dryvist/ansible-proxmox-ai/commit/cddd07fb963872d9b0341420e22a46b3d5a30faa))

## [2.60.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.60.0...v2.60.1) (2026-11-20)


### Bug Fixes

* **llm_router:** skip the schema push on a LiteLLM downgrade ([#2618](https://github.com/dryvist/ansible-proxmox-ai/issues/2618)) ([b5b68dd](https://github.com/dryvist/ansible-proxmox-ai/commit/b5b68dda62485f91d67fc095ba688fb87cefaeae))

## [2.60.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.59.1...v2.60.0) (2026-11-20)


### Features

* **agentgateway:** proxy remote MCP servers with a gateway-held credential and tool allow-list ([#2605](https://github.com/dryvist/ansible-proxmox-ai/issues/2605)) ([0c9d236](https://github.com/dryvist/ansible-proxmox-ai/commit/0c9d236edc36706308141d868d24a57e915ebdb6))
* **dify:** take private agent apps from converge-time env-doc keys ([#2604](https://github.com/dryvist/ansible-proxmox-ai/issues/2604)) ([62552c2](https://github.com/dryvist/ansible-proxmox-ai/commit/62552c2c66d57d7667bff0d0caf14f4311882c4b))


### Bug Fixes

* **agentgateway:** Dify MCP OpenBao reads run in check mode ([#2609](https://github.com/dryvist/ansible-proxmox-ai/issues/2609)) ([199fe95](https://github.com/dryvist/ansible-proxmox-ai/commit/199fe95898354b7ec03766e4734ee0b5df26993e))
* **dify_docker:** pin the agent DSL catalog to ai-llm-prompts v1.127.1 ([#2611](https://github.com/dryvist/ansible-proxmox-ai/issues/2611)) ([3f202ea](https://github.com/dryvist/ansible-proxmox-ai/commit/3f202eac758dd34731aa50d543ba7e74e39e2f65))

## [2.59.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.59.0...v2.59.1) (2026-11-20)


### Bug Fixes

* **llm_router:** pin LiteLLM back to 1.106.9 ([#2610](https://github.com/dryvist/ansible-proxmox-ai/issues/2610)) ([6db6b1e](https://github.com/dryvist/ansible-proxmox-ai/commit/6db6b1e4f0a48d885bce340f2c26b6f29be7907f))

## [2.59.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.58.1...v2.59.0) (2026-11-20)


### Features

* **agentgateway:** enable the projects module on one task sidecar ([#2599](https://github.com/dryvist/ansible-proxmox-ai/issues/2599)) ([67b2b83](https://github.com/dryvist/ansible-proxmox-ai/commit/67b2b837915d073fbaf87d998bc59f7d76b4c4a9))

## [2.58.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.58.0...v2.58.1) (2026-11-20)


### Bug Fixes

* **llm_router:** send env-marker router settings as resolved values ([#2598](https://github.com/dryvist/ansible-proxmox-ai/issues/2598)) ([37bb86a](https://github.com/dryvist/ansible-proxmox-ai/commit/37bb86ac29e87dab7c2bc615b478e4f668b76781))

## [2.58.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.57.0...v2.58.0) (2026-11-20)


### Features

* **dify_docker:** limit MCP publishing to named catalog apps ([#2591](https://github.com/dryvist/ansible-proxmox-ai/issues/2591)) ([f827a19](https://github.com/dryvist/ansible-proxmox-ai/commit/f827a199f61d7f503898b5386f4802dbe5223990))
* **drawio:** deploy Next AI Draw.io with LiteLLM ([#2593](https://github.com/dryvist/ansible-proxmox-ai/issues/2593)) ([d6e8534](https://github.com/dryvist/ansible-proxmox-ai/commit/d6e85343e54e3cc9c9e21c901823b997ff0efbf5))
* **hermes:** label each direct cron's router requests with its job name ([#2582](https://github.com/dryvist/ansible-proxmox-ai/issues/2582)) ([0ed05d5](https://github.com/dryvist/ansible-proxmox-ai/commit/0ed05d53ae685ee685491a80d9c5ba2301c3dc1c))
* **llm_router:** rebuild named roles in initial mode ([#2586](https://github.com/dryvist/ansible-proxmox-ai/issues/2586)) ([ffb5ce2](https://github.com/dryvist/ansible-proxmox-ai/commit/ffb5ce287304947963ce9baaf539cd420db3fe0d))
* **llm_router:** seed the fast-subagent role on the small capability ([#2587](https://github.com/dryvist/ansible-proxmox-ai/issues/2587)) ([a9bc427](https://github.com/dryvist/ansible-proxmox-ai/commit/a9bc4270ed4f28d06a4b553811cd047b6a4d6e24))
* **router:** upgrade LiteLLM for MCP session persistence ([#2592](https://github.com/dryvist/ansible-proxmox-ai/issues/2592)) ([656e40e](https://github.com/dryvist/ansible-proxmox-ai/commit/656e40ec70938deba71e4438afedff5f3bfe2bad))


### Bug Fixes

* **hermes_agent:** add a UTC suffix to retired profile directories ([#2589](https://github.com/dryvist/ansible-proxmox-ai/issues/2589)) ([3cee357](https://github.com/dryvist/ansible-proxmox-ai/commit/3cee3579bb467a8a47369e1e323de4e78e8af210))
* **hermes_agent:** move leftover profile directories off an identity that runs no profiles ([#2588](https://github.com/dryvist/ansible-proxmox-ai/issues/2588)) ([63a2f9c](https://github.com/dryvist/ansible-proxmox-ai/commit/63a2f9c4a273cdade95fc0c6dfa75e43b27bfb83))
* **hermes_agent:** tag each profile log input with its profile name ([#2585](https://github.com/dryvist/ansible-proxmox-ai/issues/2585)) ([c26ca9f](https://github.com/dryvist/ansible-proxmox-ai/commit/c26ca9f1f5fca6e4e213cfe1495def660e366a9b))
* **hermes_agent:** tag each profile's log input with its profile name ([c26ca9f](https://github.com/dryvist/ansible-proxmox-ai/commit/c26ca9f1f5fca6e4e213cfe1495def660e366a9b))
* **llm_router:** allow each priority team the MCP servers its keys declare ([#2579](https://github.com/dryvist/ansible-proxmox-ai/issues/2579)) ([a9a05af](https://github.com/dryvist/ansible-proxmox-ai/commit/a9a05aff539722616da631238821d4a5a960cfc3))

## [2.57.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.56.0...v2.57.0) (2026-11-20)


### Features

* **agent:** autonomous opencode-local run j-f0bc49813309d0f4 ([#2546](https://github.com/dryvist/ansible-proxmox-ai/issues/2546)) ([60a48d7](https://github.com/dryvist/ansible-proxmox-ai/commit/60a48d769d5f02cb56e1d0cf36b6d4b41a8eb21d))
* **agent:** opencode-local run j-f0bc49813309d0f4 ([60a48d7](https://github.com/dryvist/ansible-proxmox-ai/commit/60a48d769d5f02cb56e1d0cf36b6d4b41a8eb21d))
* **dify_docker:** create and store the workspace dataset API key ([#2570](https://github.com/dryvist/ansible-proxmox-ai/issues/2570)) ([7d9820f](https://github.com/dryvist/ansible-proxmox-ai/commit/7d9820f2786275b700676c1f0ea4642c7c579abe))
* **hermes_agent:** add the vikunja-pm profile on the router Vikunja write tier ([#2551](https://github.com/dryvist/ansible-proxmox-ai/issues/2551)) ([e2b3a8b](https://github.com/dryvist/ansible-proxmox-ai/commit/e2b3a8b17b35c776ac3db26596eecac21eb47005))
* **hermes_agent:** mark isolated Hermes identities by guest tag ([#2556](https://github.com/dryvist/ansible-proxmox-ai/issues/2556)) ([c6bcc52](https://github.com/dryvist/ansible-proxmox-ai/commit/c6bcc525cc2238280751ce1c78d867efc1d52d1d))
* **hermes_agent:** serve profiles that declare a2a on the gateway A2A listener ([#2550](https://github.com/dryvist/ansible-proxmox-ai/issues/2550)) ([58738c8](https://github.com/dryvist/ansible-proxmox-ai/commit/58738c81ee9065a25903c734aa0594d717a34965))
* **hermes_agent:** Splunk triage seen map, two signature rules and per-job top_n ([#2552](https://github.com/dryvist/ansible-proxmox-ai/issues/2552)) ([5533c50](https://github.com/dryvist/ansible-proxmox-ai/commit/5533c50caca74dedbabfd25bb4b4928fe268e3f5))
* **llm_router:** cap the Qwen preview at 9 rpm with a local medium fallback ([#2568](https://github.com/dryvist/ansible-proxmox-ai/issues/2568)) ([6f493db](https://github.com/dryvist/ansible-proxmox-ai/commit/6f493db7ed112430c3baa1ee45660ae8bb62c99d))
* **llm_router:** let the public sandbox key call the sandbox-only preview model ([#2541](https://github.com/dryvist/ansible-proxmox-ai/issues/2541)) ([a582b40](https://github.com/dryvist/ansible-proxmox-ai/commit/a582b40cce9a761d34a05c0b4c9fcd293ad7a377))
* **llm_router:** log cached prompt tokens per request ([#2575](https://github.com/dryvist/ansible-proxmox-ai/issues/2575)) ([e7023fb](https://github.com/dryvist/ansible-proxmox-ai/commit/e7023fb75ce0c15ce1fc061eeb8249397890e004))
* **squid:** give each isolated Hermes guest its own proxy allowlist ([#2560](https://github.com/dryvist/ansible-proxmox-ai/issues/2560)) ([bc2f5bc](https://github.com/dryvist/ansible-proxmox-ai/commit/bc2f5bc01774b2512ef9fd813a73be9d927e3452))
* **vllm_serving:** return prompt token details in usage ([#2566](https://github.com/dryvist/ansible-proxmox-ai/issues/2566)) ([bae5b9c](https://github.com/dryvist/ansible-proxmox-ai/commit/bae5b9c4b07607f61c3550b09baf2ac003edf4d6))


### Bug Fixes

* **hermes_agent:** keep Hermes-owned config.yaml keys across converges ([#2554](https://github.com/dryvist/ansible-proxmox-ai/issues/2554)) ([4d8d4d1](https://github.com/dryvist/ansible-proxmox-ai/commit/4d8d4d179c0f914faf26357dbd3626ea68759fe5))
* **hermes_agent:** pass the job name at a stale cron wall-clock call site ([#2565](https://github.com/dryvist/ansible-proxmox-ai/issues/2565)) ([4e52d37](https://github.com/dryvist/ansible-proxmox-ai/commit/4e52d370586926382168dce684a39af9668dbe1a))
* **hermes_agent:** skip checkout-sourced skill copies in a check run that moves the checkout ([#2559](https://github.com/dryvist/ansible-proxmox-ai/issues/2559)) ([b160db7](https://github.com/dryvist/ansible-proxmox-ai/commit/b160db730be10b1e440f2fb700f2dc93e7f6d6e9))
* **hermes_agent:** turn off hermes-studio MCP server injection into profile configs ([#2553](https://github.com/dryvist/ansible-proxmox-ai/issues/2553)) ([c201346](https://github.com/dryvist/ansible-proxmox-ai/commit/c201346e71b0f8ed3615481abfcb2059984e85f3))
* **hermes_agent:** watch only the crons the identity owns ([#2562](https://github.com/dryvist/ansible-proxmox-ai/issues/2562)) ([349774a](https://github.com/dryvist/ansible-proxmox-ai/commit/349774a28a99e00a269a175000ee808e08a0c53a))
* **hermes:** enable the tracker-reporter path, profile and jobs from one variable ([#2544](https://github.com/dryvist/ansible-proxmox-ai/issues/2544)) ([220907b](https://github.com/dryvist/ansible-proxmox-ai/commit/220907b028fec30d5cadefe9b6eed2845a73d4f1))
* **hermes:** gate the tracker-reporter key path, profile and jobs on one switch ([220907b](https://github.com/dryvist/ansible-proxmox-ai/commit/220907b028fec30d5cadefe9b6eed2845a73d4f1))
* **hermes:** install the pinned mcp extra into the Hermes venv ([#2578](https://github.com/dryvist/ansible-proxmox-ai/issues/2578)) ([eb2f247](https://github.com/dryvist/ansible-proxmox-ai/commit/eb2f247673638e8a6136e2162046d121f6053d6f))
* **llm_gpu_serving:** return prompt token details in vLLM usage ([#2572](https://github.com/dryvist/ansible-proxmox-ai/issues/2572)) ([1c4e26d](https://github.com/dryvist/ansible-proxmox-ai/commit/1c4e26dc33929e53d7c67039accb1f5a83dfa7e2))
* **llm_model_campaign:** end a lane-busy latency gate trip as a clean skip ([ae5e7e4](https://github.com/dryvist/ansible-proxmox-ai/commit/ae5e7e4ede00638e938c77d3e2abc3c3503ce85c))
* **llm_router:** close the read-tier probe stray task instead of deleting it ([#2549](https://github.com/dryvist/ansible-proxmox-ai/issues/2549)) ([76f1a51](https://github.com/dryvist/ansible-proxmox-ai/commit/76f1a51aa88b69e4f93e28ab82e48498b77aa9f5))
* **llm_router:** close the read-tier probe's stray task instead of deleting it ([76f1a51](https://github.com/dryvist/ansible-proxmox-ai/commit/76f1a51aa88b69e4f93e28ab82e48498b77aa9f5))
* **llm_router:** drop the go-glm-5.2 registry entry ([#2574](https://github.com/dryvist/ansible-proxmox-ai/issues/2574)) ([73845f8](https://github.com/dryvist/ansible-proxmox-ai/commit/73845f8a8f841774f35b729e5a5f8444e84e6f36))
* **nixos_deploy:** run the controller-side rebuild with the playbook's interpreter ([#2547](https://github.com/dryvist/ansible-proxmox-ai/issues/2547)) ([6f01054](https://github.com/dryvist/ansible-proxmox-ai/commit/6f01054c1342972291917fdc6a6c4b28746b0431))
* **openbao_secrets:** read a roster agent's ai/&lt;agent&gt; leaf as optional ([#2573](https://github.com/dryvist/ansible-proxmox-ai/issues/2573)) ([df3503e](https://github.com/dryvist/ansible-proxmox-ai/commit/df3503e054c70a30aac79561b247fdc54c5bcbd8))

## [2.56.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.55.0...v2.56.0) (2026-11-16)


### Features

* **agent-roster:** skip gateway keys for registry callers that declare none ([#2542](https://github.com/dryvist/ansible-proxmox-ai/issues/2542)) ([9e64fd6](https://github.com/dryvist/ansible-proxmox-ai/commit/9e64fd6c93ec0e467dfc5dd37fa48501b31cbca8))
* **hermes_agent:** add the read-only tracker reporter profile and its report jobs ([#2532](https://github.com/dryvist/ansible-proxmox-ai/issues/2532)) ([c97b75e](https://github.com/dryvist/ansible-proxmox-ai/commit/c97b75ed284b27db6bed45b885e775fb1287bb8c))
* **llm_serving_declared_metrics:** publish a declared maximum generation rate ([#2539](https://github.com/dryvist/ansible-proxmox-ai/issues/2539)) ([bf5e3f4](https://github.com/dryvist/ansible-proxmox-ai/commit/bf5e3f4c654046fd6daf8462551e1ec7b67426a3))

## [2.55.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.54.0...v2.55.0) (2026-11-16)


### Features

* **hermes_agent:** admit the runtime install hosts and skip the browser download for the isolated guest ([#2533](https://github.com/dryvist/ansible-proxmox-ai/issues/2533)) ([2a0c6a1](https://github.com/dryvist/ansible-proxmox-ai/commit/2a0c6a15d823d0b67fc8078e97363d4f208c64fd))

## [2.54.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.53.0...v2.54.0) (2026-11-16)


### Features

* **dify_docker:** add an import-only tag ([#2522](https://github.com/dryvist/ansible-proxmox-ai/issues/2522)) ([5759af2](https://github.com/dryvist/ansible-proxmox-ai/commit/5759af2e33d7cfe05a4e3fb4e9feece204056806))
* **hermes_agent:** allow several report channels per profile and a run tail ([#2524](https://github.com/dryvist/ansible-proxmox-ai/issues/2524)) ([9d1a4da](https://github.com/dryvist/ansible-proxmox-ai/commit/9d1a4da3db5a23a8f78248bf452edef1f346212b))
* **openbao_secrets:** declare the gated usage key path for the local-llm domain ([#2520](https://github.com/dryvist/ansible-proxmox-ai/issues/2520)) ([d4fe7a2](https://github.com/dryvist/ansible-proxmox-ai/commit/d4fe7a287263c353bee5fd0798ffaae1a40d3671))


### Bug Fixes

* **hermes_agent:** keep the home automation platform adapter off in profiles ([#2528](https://github.com/dryvist/ansible-proxmox-ai/issues/2528)) ([0d5e9e8](https://github.com/dryvist/ansible-proxmox-ai/commit/0d5e9e8ec23ea179aaf4b14c016c908c9bf5e999))
* **hermes_agent:** run the runtime install through the isolated guest proxy ([#2525](https://github.com/dryvist/ansible-proxmox-ai/issues/2525)) ([29aec9c](https://github.com/dryvist/ansible-proxmox-ai/commit/29aec9cc1c4b2f232ec21876520b52f93eca4541))
* **llm_router:** admit each vllm lane on its own load-and-serve result ([#2527](https://github.com/dryvist/ansible-proxmox-ai/issues/2527)) ([e49831b](https://github.com/dryvist/ansible-proxmox-ai/commit/e49831b88e1a439a2a5979ce0fb65bd17821ee43))

## [2.53.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.52.1...v2.53.0) (2026-11-16)


### Features

* **llm_router:** add an optional plan-usage pass-through route ([#2519](https://github.com/dryvist/ansible-proxmox-ai/issues/2519)) ([361dc53](https://github.com/dryvist/ansible-proxmox-ai/commit/361dc5374d526fd73ffdc57e192e3bceaade9409))

## [2.52.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.52.0...v2.52.1) (2026-11-16)


### Bug Fixes

* **hermes_agent:** refresh the package index before installing prerequisites ([#2516](https://github.com/dryvist/ansible-proxmox-ai/issues/2516)) ([1d2de21](https://github.com/dryvist/ansible-proxmox-ai/commit/1d2de21c4103d5091dd1e3b32e103feac173c10c))

## [2.52.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.51.1...v2.52.0) (2026-11-15)


### Features

* **inventory:** pass a declared GPU lane label through as a host variable ([#2511](https://github.com/dryvist/ansible-proxmox-ai/issues/2511)) ([7c50914](https://github.com/dryvist/ansible-proxmox-ai/commit/7c509145558651fd5b8754e3a52de9a258343cc1))


### Bug Fixes

* **agents:** point Hermes guests at the internal apt caches ([#2507](https://github.com/dryvist/ansible-proxmox-ai/issues/2507)) ([74b37ad](https://github.com/dryvist/ansible-proxmox-ai/commit/74b37ad2402f774442a0a46718f330ec3303a728))

## [2.51.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.51.0...v2.51.1) (2026-11-15)


### Bug Fixes

* **squid:** match egress clients by MAC address ([#2502](https://github.com/dryvist/ansible-proxmox-ai/issues/2502)) ([c45ac87](https://github.com/dryvist/ansible-proxmox-ai/commit/c45ac875f950605e0bcbe0a8f4922a8c614c7a26))

## [2.51.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.50.0...v2.51.0) (2026-11-15)


### Features

* **hermes_agent:** add a research posture for the pepper identity ([#2490](https://github.com/dryvist/ansible-proxmox-ai/issues/2490)) ([dacee77](https://github.com/dryvist/ansible-proxmox-ai/commit/dacee77d458b75200b2e5f83875d621dc42467e7))
* **hermes_agent:** add the hourly AI news job for the pepper identity ([#2496](https://github.com/dryvist/ansible-proxmox-ai/issues/2496)) ([1cd80e6](https://github.com/dryvist/ansible-proxmox-ai/commit/1cd80e6d7809ff93c0049e8f06503bd0a74d5db0))

## [2.50.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.49.0...v2.50.0) (2026-11-15)


### Features

* **crawl4ai_docker:** default the API token from the apps domain ([#2487](https://github.com/dryvist/ansible-proxmox-ai/issues/2487)) ([f11d292](https://github.com/dryvist/ansible-proxmox-ai/commit/f11d292284760b857111e422bcad6338b06d0519))

## [2.49.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.48.1...v2.49.0) (2026-11-15)


### Features

* **llm_router:** add the workstation proxy aliases to priority tier 0 ([#2483](https://github.com/dryvist/ansible-proxmox-ai/issues/2483)) ([9404092](https://github.com/dryvist/ansible-proxmox-ai/commit/940409237a4bab829d5e467bb83aac5744df8cec))

## [2.48.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.48.0...v2.48.1) (2026-11-15)


### Bug Fixes

* **herdr:** use the NixOS interpreter and deploy before any guest module runs ([#2477](https://github.com/dryvist/ansible-proxmox-ai/issues/2477)) ([6529dd8](https://github.com/dryvist/ansible-proxmox-ai/commit/6529dd82a703a03cc7383a694ad70de5a7604bbb))

## [2.48.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.47.2...v2.48.0) (2026-11-14)


### Features

* **agent:** zcode run j-af57754f42ef2adb ([f62c4ed](https://github.com/dryvist/ansible-proxmox-ai/commit/f62c4edddddcef1c33f13977217492d86d2c55e0))


### Bug Fixes

* **dify_docker:** skip an app with an unresolved tool provider in an import-all run ([#2474](https://github.com/dryvist/ansible-proxmox-ai/issues/2474)) ([f62c4ed](https://github.com/dryvist/ansible-proxmox-ai/commit/f62c4edddddcef1c33f13977217492d86d2c55e0))

## [2.47.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.47.1...v2.47.2) (2026-11-14)


### Bug Fixes

* **dify_docker:** pin the agent catalog to ai-llm-prompts v1.114.2 ([#2469](https://github.com/dryvist/ansible-proxmox-ai/issues/2469)) ([774c6d7](https://github.com/dryvist/ansible-proxmox-ai/commit/774c6d7b20588a99395e48609eca429f2af158d3))

## [2.47.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.47.0...v2.47.1) (2026-11-14)


### Bug Fixes

* **dify_docker:** skip a catalog app whose variables are not declared ([#2464](https://github.com/dryvist/ansible-proxmox-ai/issues/2464)) ([bd31e50](https://github.com/dryvist/ansible-proxmox-ai/commit/bd31e505564e8c0ba90eb9cf61970f6e8dd9d26d))

## [2.47.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.46.0...v2.47.0) (2026-11-14)


### Features

* **agent:** zcode run j-6e94a3f484545cc5 ([f480a58](https://github.com/dryvist/ansible-proxmox-ai/commit/f480a581088f96c9c1275a0604a190eb8c8b7d80))


### Bug Fixes

* **renovate:** hold ansible-core to the series the pinned ansible accepts ([#2462](https://github.com/dryvist/ansible-proxmox-ai/issues/2462)) ([f480a58](https://github.com/dryvist/ansible-proxmox-ai/commit/f480a581088f96c9c1275a0604a190eb8c8b7d80))

## [2.46.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.45.0...v2.46.0) (2026-11-14)


### Features

* **agent:** zcode run j-a94cb0ac99aa4ffc ([7e963bd](https://github.com/dryvist/ansible-proxmox-ai/commit/7e963bddf6e3fd071c4e000c1fdab6a36751de75))


### Bug Fixes

* **dify_docker:** leave built-in tool providers undeclared by default ([#2459](https://github.com/dryvist/ansible-proxmox-ai/issues/2459)) ([7e963bd](https://github.com/dryvist/ansible-proxmox-ai/commit/7e963bddf6e3fd071c4e000c1fdab6a36751de75))

## [2.45.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.44.2...v2.45.0) (2026-11-14)


### Features

* **agent:** zcode run j-e5c0482d698a0659 ([63842a6](https://github.com/dryvist/ansible-proxmox-ai/commit/63842a66df88c421b5b939a8fcd90e969d72bd3d))


### Bug Fixes

* **campaign:** create and collect cell results on the right host ([#2447](https://github.com/dryvist/ansible-proxmox-ai/issues/2447)) ([bc19bed](https://github.com/dryvist/ansible-proxmox-ai/commit/bc19bedc4430e199e5fa25ae47093af10bed28c8))
* **campaign:** pass only options the result converter accepts ([#2451](https://github.com/dryvist/ansible-proxmox-ai/issues/2451)) ([19a8257](https://github.com/dryvist/ansible-proxmox-ai/commit/19a8257d3a409df10357f32b8294cde823cafda2))
* **campaign:** run controller-side latency gate queries without privilege escalation ([#2445](https://github.com/dryvist/ansible-proxmox-ai/issues/2445)) ([3da2aa8](https://github.com/dryvist/ansible-proxmox-ai/commit/3da2aa88a02474ded8f17527161cfb138da2acf1))
* **campaign:** run the recipe row executable with its arguments ([#2449](https://github.com/dryvist/ansible-proxmox-ai/issues/2449)) ([815e1e8](https://github.com/dryvist/ansible-proxmox-ai/commit/815e1e8faf038109de2ca6445d4cf07615a3e7fc))
* **nvidia_gpu_guest:** install transformers with the lm-eval tool ([#2450](https://github.com/dryvist/ansible-proxmox-ai/issues/2450)) ([02a3f4b](https://github.com/dryvist/ansible-proxmox-ai/commit/02a3f4be7df2ba742af86327a6d0c94020390705))
* **trials:** set facts before the task that reads them ([#2444](https://github.com/dryvist/ansible-proxmox-ai/issues/2444)) ([63842a6](https://github.com/dryvist/ansible-proxmox-ai/commit/63842a66df88c421b5b939a8fcd90e969d72bd3d))

## [2.44.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.44.1...v2.44.2) (2026-11-14)


### Bug Fixes

* **campaign:** count the sample slices in a task of their own ([#2439](https://github.com/dryvist/ansible-proxmox-ai/issues/2439)) ([592db9b](https://github.com/dryvist/ansible-proxmox-ai/commit/592db9bc0d81c8ce461e72b23f2f06d4a61ac52d))

## [2.44.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.44.0...v2.44.1) (2026-11-14)


### Bug Fixes

* **campaign:** apply privilege inside the trial role includes ([#2435](https://github.com/dryvist/ansible-proxmox-ai/issues/2435)) ([b0fb8c0](https://github.com/dryvist/ansible-proxmox-ai/commit/b0fb8c0946ba8cec9a5dccee4e564cc228fecb99))

## [2.44.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.43.0...v2.44.0) (2026-11-14)


### Features

* **agent:** zcode run j-ec68eb8a7c84a593 ([366ae1d](https://github.com/dryvist/ansible-proxmox-ai/commit/366ae1de250ec6f8a13fe5dcb647e5fa02476115))

## [2.43.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.42.0...v2.43.0) (2026-11-14)


### Features

* **ai:** install Crawl4AI 0.9.5 in its own guest ([#2363](https://github.com/dryvist/ansible-proxmox-ai/issues/2363)) ([f5a6701](https://github.com/dryvist/ansible-proxmox-ai/commit/f5a670169277108f2289df62cd6f3f5da159d0c3))
* **benchmark-run:** add the tau2 suite with a bearer key read from the secret store ([#2346](https://github.com/dryvist/ansible-proxmox-ai/issues/2346)) ([2ad553c](https://github.com/dryvist/ansible-proxmox-ai/commit/2ad553c30f7399344e918fb4f22e9d4798c3b6af))
* **crawl4ai_docker:** default the API token from the apps domain ([#2383](https://github.com/dryvist/ansible-proxmox-ai/issues/2383)) ([bb6268f](https://github.com/dryvist/ansible-proxmox-ai/commit/bb6268fed3ddbe1de84f5848c78e14be9c3bb093))
* **crawl4ai_docker:** read API token from OpenBao first ([bb6268f](https://github.com/dryvist/ansible-proxmox-ai/commit/bb6268fed3ddbe1de84f5848c78e14be9c3bb093))
* **dify_docker:** declare PR automation shadow variables in inventory ([#2373](https://github.com/dryvist/ansible-proxmox-ai/issues/2373)) ([d28fb8c](https://github.com/dryvist/ansible-proxmox-ai/commit/d28fb8cb339c1dac26afdddad5da603bd938284b))
* **dify_docker:** provision pinned Dify tool providers ([#2372](https://github.com/dryvist/ansible-proxmox-ai/issues/2372)) ([41ba75f](https://github.com/dryvist/ansible-proxmox-ai/commit/41ba75f27b0fcda44515a9994f923f2dd9249b00))
* **dify_docker:** register the Vikunja clerk MCP provider ([#2392](https://github.com/dryvist/ansible-proxmox-ai/issues/2392)) ([d1c016f](https://github.com/dryvist/ansible-proxmox-ai/commit/d1c016f5c68516c9e9101ace1d581cbe43a81b1f))
* **herdr_server:** start and probe the Orca server ([#2405](https://github.com/dryvist/ansible-proxmox-ai/issues/2405)) ([632c4bb](https://github.com/dryvist/ansible-proxmox-ai/commit/632c4bbb2f5175f22001a92fc93ce254f11107ee))
* **hermes_agent:** allow a per-job wall-clock limit for cron jobs ([#2398](https://github.com/dryvist/ansible-proxmox-ai/issues/2398)) ([a62e204](https://github.com/dryvist/ansible-proxmox-ai/commit/a62e20490b666e4d5ff11526b8b2c43dc85781a6))
* **hermes_agent:** allow a per-job wall-clock limit for long cron runs ([a62e204](https://github.com/dryvist/ansible-proxmox-ai/commit/a62e20490b666e4d5ff11526b8b2c43dc85781a6))
* **hermes_agent:** enable zammad-review when configured ([#2400](https://github.com/dryvist/ansible-proxmox-ai/issues/2400)) ([ce11a4c](https://github.com/dryvist/ansible-proxmox-ai/commit/ce11a4cccff76b6e6aa2ea0240d3a2fe065911c1))
* **hermes_agent:** give the private identity two hourly and two daily local jobs ([#2397](https://github.com/dryvist/ansible-proxmox-ai/issues/2397)) ([9468c76](https://github.com/dryvist/ansible-proxmox-ai/commit/9468c76f2b6fcc99df04113cb29b817c93684060))
* **hermes_agent:** kanban toolset, empty default assignee and converge contract asserts ([#2367](https://github.com/dryvist/ansible-proxmox-ai/issues/2367)) ([0362601](https://github.com/dryvist/ansible-proxmox-ai/commit/0362601b668f51c9efa46c08e023140ebbba0a94))
* **hermes_agent:** run zammad-review in homelab-admin when its credentials exist ([ce11a4c](https://github.com/dryvist/ansible-proxmox-ai/commit/ce11a4cccff76b6e6aa2ea0240d3a2fe065911c1))
* **hermes_agent:** schedule hourly local agent jobs ([#2376](https://github.com/dryvist/ansible-proxmox-ai/issues/2376)) ([319a094](https://github.com/dryvist/ansible-proxmox-ai/commit/319a0944d70ddd46f036e6feed144575cbb8c269))
* **llm-router:** add QwenCloud Token Plan model entries ([#2368](https://github.com/dryvist/ansible-proxmox-ai/issues/2368)) ([6bab7e9](https://github.com/dryvist/ansible-proxmox-ai/commit/6bab7e97d8d28585bb44ad529b70ce496763a82f))
* **model_campaign:** resolve authenticated lm-eval inputs and small-lane metadata ([#2395](https://github.com/dryvist/ansible-proxmox-ai/issues/2395)) ([7288da4](https://github.com/dryvist/ansible-proxmox-ai/commit/7288da441e0fe47e0fd445d0939ef209ae89075f))
* serve dense-layout image text on Vulkan ([#2419](https://github.com/dryvist/ansible-proxmox-ai/issues/2419)) ([60884e5](https://github.com/dryvist/ansible-proxmox-ai/commit/60884e58647e7f51d1fad437f8c4e7da4b25dfe0))


### Bug Fixes

* **dify_docker:** install tool providers only for selected apps that bind them ([#2384](https://github.com/dryvist/ansible-proxmox-ai/issues/2384)) ([49d6ded](https://github.com/dryvist/ansible-proxmox-ai/commit/49d6dedcb26653e9d0b41a6a20bbfa48d83c6976))
* **dify_docker:** pin the agent DSL catalog to ai-llm-prompts v1.109.1 ([#2381](https://github.com/dryvist/ansible-proxmox-ai/issues/2381)) ([7b798fe](https://github.com/dryvist/ansible-proxmox-ai/commit/7b798fe6133a471a786816d490fe9346768d4991))
* **dify_docker:** pin the agent DSL catalog to ai-llm-prompts v1.111.1 ([#2394](https://github.com/dryvist/ansible-proxmox-ai/issues/2394)) ([5d5fc8d](https://github.com/dryvist/ansible-proxmox-ai/commit/5d5fc8d8b91a18241a3427708d34b604fb3dbdd0))
* **dify_docker:** resolve tool plugin pins through the per-version Marketplace endpoint ([#2380](https://github.com/dryvist/ansible-proxmox-ai/issues/2380)) ([ff2a3f9](https://github.com/dryvist/ansible-proxmox-ai/commit/ff2a3f982bd31b04f5f7a5d07c7171e962d56076))
* **hermes_agent:** give the log route its own import ([#2399](https://github.com/dryvist/ansible-proxmox-ai/issues/2399)) ([acebe69](https://github.com/dryvist/ansible-proxmox-ai/commit/acebe698297d3bf96094b44e2e8b39ad714f700e))
* **hermes_agent:** let a logging-only run reach the Hermes log route ([acebe69](https://github.com/dryvist/ansible-proxmox-ai/commit/acebe698297d3bf96094b44e2e8b39ad714f700e))
* **hermes_agent:** pass the kanban precheck on the canonical DB and warn on other copies ([#2390](https://github.com/dryvist/ansible-proxmox-ai/issues/2390)) ([0af9d4b](https://github.com/dryvist/ansible-proxmox-ai/commit/0af9d4bdbf3bbb905e701cf7cb31846c148dddd9))
* **hermes_agent:** pin the prompt catalog to v1.108.0 ([#2379](https://github.com/dryvist/ansible-proxmox-ai/issues/2379)) ([d21e1f8](https://github.com/dryvist/ansible-proxmox-ai/commit/d21e1f86e486ab9e42be8b743b6be36b1874e2e7))
* **hermes_agent:** restrict Pepper digest destinations ([#2371](https://github.com/dryvist/ansible-proxmox-ai/issues/2371)) ([2c21d40](https://github.com/dryvist/ansible-proxmox-ai/commit/2c21d40bfa368dec510d1095a0d200bb86ba22dc))
* **hermes_agent:** size the agent run budget to the longest cron job limit ([#2410](https://github.com/dryvist/ansible-proxmox-ai/issues/2410)) ([d4a17fa](https://github.com/dryvist/ansible-proxmox-ai/commit/d4a17fa79770f7d859dec6ae394d4a89fa08f791))
* **inventory:** generic defaults for two repository references ([#2423](https://github.com/dryvist/ansible-proxmox-ai/issues/2423)) ([60b88ad](https://github.com/dryvist/ansible-proxmox-ai/commit/60b88adf02c3ca246b0512bd46d36359e9f5c5b9))
* **llm_router:** add the Qwen Token Plan path ([#2374](https://github.com/dryvist/ansible-proxmox-ai/issues/2374)) ([431f4d8](https://github.com/dryvist/ansible-proxmox-ai/commit/431f4d8de35d9ece5ee003913dfbf1dbeda8269f))
* **llm_router:** block sentence-chained transfers of a named sensitive item ([00a3f40](https://github.com/dryvist/ansible-proxmox-ai/commit/00a3f401f7311153f2e439725abc81507420025f))
* **llm_router:** block verb-led chained transfers of a named sensitive item ([#2414](https://github.com/dryvist/ansible-proxmox-ai/issues/2414)) ([00a3f40](https://github.com/dryvist/ansible-proxmox-ai/commit/00a3f401f7311153f2e439725abc81507420025f))
* **llm_router:** cap local model context at 200000 ([#2375](https://github.com/dryvist/ansible-proxmox-ai/issues/2375)) ([79afa35](https://github.com/dryvist/ansible-proxmox-ai/commit/79afa3543f864a90c9bba4e5ea0d8d1189c1d241))
* **llm_router:** fail when a seeded Qwen cloud model drops from the rendered list ([#2393](https://github.com/dryvist/ansible-proxmox-ai/issues/2393)) ([d5f7ecc](https://github.com/dryvist/ansible-proxmox-ai/commit/d5f7ecc67bdb3fcb4e2e7fbcffefca7b14475d19))
* **llm_router:** label each deployment with the accelerator that serves it ([#2415](https://github.com/dryvist/ansible-proxmox-ai/issues/2415)) ([3582cb7](https://github.com/dryvist/ansible-proxmox-ai/commit/3582cb7400088199f6ff47d33c9a9bf81dc21319))
* **llm_router:** refuse a key rotation that cannot re-mint every flagged alias ([#2362](https://github.com/dryvist/ansible-proxmox-ai/issues/2362)) ([dad26e9](https://github.com/dryvist/ansible-proxmox-ai/commit/dad26e9e0926e9149a7e132c79bdaa0077fbb43c))
* **llm_serving_declared_metrics:** create the textfile collector directory or fail ([#2404](https://github.com/dryvist/ansible-proxmox-ai/issues/2404)) ([32a8812](https://github.com/dryvist/ansible-proxmox-ai/commit/32a8812cfb118c0e0ebcdd882a7ab2760b5b39a5))
* **llm:** target the medium lane's served profile in the model campaign ([#2391](https://github.com/dryvist/ansible-proxmox-ai/issues/2391)) ([3161b73](https://github.com/dryvist/ansible-proxmox-ai/commit/3161b731fc43ffaf7a1f80bd97fcba4c43b9e763))
* prefer canonical catalog model matches ([#2417](https://github.com/dryvist/ansible-proxmox-ai/issues/2417)) ([10e3181](https://github.com/dryvist/ansible-proxmox-ai/commit/10e31819ae799c94581339de481e893218e0c86d))

## [2.42.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.41.0...v2.42.0) (2026-11-12)


### Features

* **agent:** autonomous opencode-local run j-0d10009e22414316 ([#2310](https://github.com/dryvist/ansible-proxmox-ai/issues/2310)) ([b4fed11](https://github.com/dryvist/ansible-proxmox-ai/commit/b4fed11ddce9e8f75432d178792204e64d59d607))
* **agent:** opencode-local run j-0d10009e22414316 ([b4fed11](https://github.com/dryvist/ansible-proxmox-ai/commit/b4fed11ddce9e8f75432d178792204e64d59d607))
* **agent:** zcode run j-1e9f95191a9dd6b8 ([a7d7224](https://github.com/dryvist/ansible-proxmox-ai/commit/a7d722419513085972c460a98eca70009776fa85))
* **dify:** read declared catalog app config from a per-app OpenBao leaf ([#2360](https://github.com/dryvist/ansible-proxmox-ai/issues/2360)) ([0bf4bef](https://github.com/dryvist/ansible-proxmox-ai/commit/0bf4befba41174e52c0942106b999906d7af314a))
* **dify:** set declared environment variables and tool provider ids on catalog apps ([#2351](https://github.com/dryvist/ansible-proxmox-ai/issues/2351)) ([a9cbceb](https://github.com/dryvist/ansible-proxmox-ai/commit/a9cbceb73699807e19698236b151a822df3ff845))
* **hermes_agent:** run Hermes crons on the small lane ([#2314](https://github.com/dryvist/ansible-proxmox-ai/issues/2314)) ([2d5d650](https://github.com/dryvist/ansible-proxmox-ai/commit/2d5d650f06a545e1eb618a4f21285d04f7086300))
* **hermes:** deliver Donna job output to her Slack channel ([#2324](https://github.com/dryvist/ansible-proxmox-ai/issues/2324)) ([9fc953c](https://github.com/dryvist/ansible-proxmox-ai/commit/9fc953c79b69a63eb083859b4d6afbf5a68527fa))
* **hermes:** read profile Slack channels from the identity OpenBao domain ([#2330](https://github.com/dryvist/ansible-proxmox-ai/issues/2330)) ([953ee7e](https://github.com/dryvist/ansible-proxmox-ai/commit/953ee7ef8a92f9762922563a58a3957abe091555))
* **hermes:** read profile Slack channels from the identity's OpenBao domain ([953ee7e](https://github.com/dryvist/ansible-proxmox-ai/commit/953ee7ef8a92f9762922563a58a3957abe091555))
* **inventory:** enable the OpenHands router key ([#2333](https://github.com/dryvist/ansible-proxmox-ai/issues/2333)) ([de47d70](https://github.com/dryvist/ansible-proxmox-ai/commit/de47d709a55d8d73457e170fb6f7d84acc440a4c))
* **llm_gpu:** publish declared serving slots and context per slot ([#2354](https://github.com/dryvist/ansible-proxmox-ai/issues/2354)) ([6a7380f](https://github.com/dryvist/ansible-proxmox-ai/commit/6a7380f438524426be449865318983c8b85b82bd))
* **llm_model_trial:** serve a digest-pinned container candidate on a separate trial guest ([#2316](https://github.com/dryvist/ansible-proxmox-ai/issues/2316)) ([00e8583](https://github.com/dryvist/ansible-proxmox-ai/commit/00e858337433faa3d4e242442a6ca6c946fb847e))
* **nvidia_container_toolkit:** add an opt-in GPU container runtime for trial guests ([#2317](https://github.com/dryvist/ansible-proxmox-ai/issues/2317)) ([8f675e2](https://github.com/dryvist/ansible-proxmox-ai/commit/8f675e276a45eb74230bb62fc2e809207c40643d))


### Bug Fixes

* **dify:** check unmapped placeholders and empty variables, protect run-minted accessors, reject null KV fields ([#2353](https://github.com/dryvist/ansible-proxmox-ai/issues/2353)) ([c39bc74](https://github.com/dryvist/ansible-proxmox-ai/commit/c39bc747156ce8b35c288ae8f74a07a5a74589ed))
* **hermes:** copy the llm-wiki skill from the Hermes optional-skills path ([#2328](https://github.com/dryvist/ansible-proxmox-ai/issues/2328)) ([dbc31e5](https://github.com/dryvist/ansible-proxmox-ai/commit/dbc31e5e231b675142abeaadb32ff7057cabee23))
* **hermes:** keep Donna failure notices off her main channel ([#2332](https://github.com/dryvist/ansible-proxmox-ai/issues/2332)) ([8ae1a75](https://github.com/dryvist/ansible-proxmox-ai/commit/8ae1a75e4f0d75c733b49cbe8e7be21e237d79f5))
* **hermes:** place profile script-job scripts and restart on a version change ([#2337](https://github.com/dryvist/ansible-proxmox-ai/issues/2337)) ([b587ed7](https://github.com/dryvist/ansible-proxmox-ai/commit/b587ed7b8a98819a44766aa7d1e838337858cc86))
* **hermes:** refuse a Donna cron job that targets her main channel ([#2338](https://github.com/dryvist/ansible-proxmox-ai/issues/2338)) ([cf7e7b6](https://github.com/dryvist/ansible-proxmox-ai/commit/cf7e7b62c946c2df762593a8f32d38b1cdb651f5))
* **hermes:** run agentic crons on the medium role ([#2335](https://github.com/dryvist/ansible-proxmox-ai/issues/2335)) ([0c337d6](https://github.com/dryvist/ansible-proxmox-ai/commit/0c337d6334e0a330bf96fe7be7be0cb6ad55cdac))
* **hermes:** stop installing the zammad-review cron job ([#2361](https://github.com/dryvist/ansible-proxmox-ai/issues/2361)) ([5f31b46](https://github.com/dryvist/ansible-proxmox-ai/commit/5f31b460761920c5406f0f4185558267513cfbb4))
* **hermes:** turn off Slack gateway lifecycle notices ([#2336](https://github.com/dryvist/ansible-proxmox-ai/issues/2336)) ([1d387fe](https://github.com/dryvist/ansible-proxmox-ai/commit/1d387fefe021b39a0b380d1826c0d4581c91da64))
* **inventory:** declare the live vLLM profile and select the campaign target by lane ([#2343](https://github.com/dryvist/ansible-proxmox-ai/issues/2343)) ([102ae9d](https://github.com/dryvist/ansible-proxmox-ai/commit/102ae9dd705922a402b121ebd540d85d321353b6))
* **laya_systemone:** pick the CUDA torch backend from the host driver ([#2341](https://github.com/dryvist/ansible-proxmox-ai/issues/2341)) ([a9f8590](https://github.com/dryvist/ansible-proxmox-ai/commit/a9f8590142c68c9bca99ecefac7c52b4e34f85e3))
* **laya_systemone:** require an explicit fine-tune action ([#2334](https://github.com/dryvist/ansible-proxmox-ai/issues/2334)) ([088e11f](https://github.com/dryvist/ansible-proxmox-ai/commit/088e11ff24ac1141dccd633ceb3453a7c0b38d33))
* **llm_model_trial:** accept one inventory host name as the trial target ([#2322](https://github.com/dryvist/ansible-proxmox-ai/issues/2322)) ([653e8f3](https://github.com/dryvist/ansible-proxmox-ai/commit/653e8f3f42178f1d45cdf410bc342d464fb31039))
* **llm_model_trial:** download container candidate files before the baseline stops ([#2319](https://github.com/dryvist/ansible-proxmox-ai/issues/2319)) ([112b016](https://github.com/dryvist/ansible-proxmox-ai/commit/112b01645b6871924d7f183c00eb9728885cc9d2))
* **llm_model_trial:** name the baseline GPU guest by group or one host ([#2329](https://github.com/dryvist/ansible-proxmox-ai/issues/2329)) ([d43bc49](https://github.com/dryvist/ansible-proxmox-ai/commit/d43bc49a0d8a863c4871646377d098bf7f9b2e3e))
* **llm_router:** declare the Studio direct model on the keys that use it ([#2344](https://github.com/dryvist/ansible-proxmox-ai/issues/2344)) ([8adc534](https://github.com/dryvist/ansible-proxmox-ai/commit/8adc534c97f7ce3f91f7f4b468a5a99748171a8a))
* **llm-router:** classify numbers and booleans in untrusted requests as text and log the unsupported category ([#2331](https://github.com/dryvist/ansible-proxmox-ai/issues/2331)) ([f6163c7](https://github.com/dryvist/ansible-proxmox-ai/commit/f6163c704f811012697c9a4c2702d925ad6b3826))
* **nvidia_container_toolkit:** install Docker through the artifact cache proxy on trial guests ([#2325](https://github.com/dryvist/ansible-proxmox-ai/issues/2325)) ([5ffe3ef](https://github.com/dryvist/ansible-proxmox-ai/commit/5ffe3efeb44ff7727fdef31fe05d96a0171baaf9))
* **nvidia_container_toolkit:** install the toolkit from NVIDIA's CUDA apt repository ([#2326](https://github.com/dryvist/ansible-proxmox-ai/issues/2326)) ([471bfe1](https://github.com/dryvist/ansible-proxmox-ai/commit/471bfe155b08cf5a536ed05f6a5c361c3d49f7fb))
* **nvidia_container_toolkit:** load the inventory before the container trial play ([#2320](https://github.com/dryvist/ansible-proxmox-ai/issues/2320)) ([8c7c317](https://github.com/dryvist/ansible-proxmox-ai/commit/8c7c317126cb1c0bbaef7e481e07263f33889486))
* replace private names with role words ([#2327](https://github.com/dryvist/ansible-proxmox-ai/issues/2327)) ([a7d7224](https://github.com/dryvist/ansible-proxmox-ai/commit/a7d722419513085972c460a98eca70009776fa85))


### Performance

* **hermes:** fetch only the cron domains on a hermes_crons-only run ([#2340](https://github.com/dryvist/ansible-proxmox-ai/issues/2340)) ([b7c576f](https://github.com/dryvist/ansible-proxmox-ai/commit/b7c576fe43eb9eb2835674d082b802fca6440848))

## [2.41.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.40.0...v2.41.0) (2026-11-09)


### Features

* **agent:** autonomous opencode-local run j-b25b90d676380058 ([#2307](https://github.com/dryvist/ansible-proxmox-ai/issues/2307)) ([6bf4920](https://github.com/dryvist/ansible-proxmox-ai/commit/6bf4920fcf31e124c50034a455abd8906f20a8d9))
* **agent:** opencode-local run j-b25b90d676380058 ([6bf4920](https://github.com/dryvist/ansible-proxmox-ai/commit/6bf4920fcf31e124c50034a455abd8906f20a8d9))

## [2.40.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.39.0...v2.40.0) (2026-11-09)


### Features

* **agent:** autonomous opencode-local run j-b42e0fde4fe55d1e ([#2303](https://github.com/dryvist/ansible-proxmox-ai/issues/2303)) ([897729f](https://github.com/dryvist/ansible-proxmox-ai/commit/897729f4c01e698379c82dcbd2bf949e6041db56))
* **agent:** opencode-local run j-5295bfd7e5c32aec ([1968a4f](https://github.com/dryvist/ansible-proxmox-ai/commit/1968a4f3b6c2d06fbc8385b3de16398e89208686))
* **agent:** opencode-local run j-b42e0fde4fe55d1e ([897729f](https://github.com/dryvist/ansible-proxmox-ai/commit/897729f4c01e698379c82dcbd2bf949e6041db56))
* **agent:** zcode run j-bca4395954ba988d ([a58f0cc](https://github.com/dryvist/ansible-proxmox-ai/commit/a58f0cc38f6df0724be4384a863f6cc93c9209d6))


### Bug Fixes

* **hermes_agent:** let each component tag run only its own tasks ([#2299](https://github.com/dryvist/ansible-proxmox-ai/issues/2299)) ([a58f0cc](https://github.com/dryvist/ansible-proxmox-ai/commit/a58f0cc38f6df0724be4384a863f6cc93c9209d6))
* **llm_router:** retry a saturated small lane before refusing untrusted content ([#2300](https://github.com/dryvist/ansible-proxmox-ai/issues/2300)) ([1968a4f](https://github.com/dryvist/ansible-proxmox-ai/commit/1968a4f3b6c2d06fbc8385b3de16398e89208686))

## [2.39.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.38.1...v2.39.0) (2026-11-09)


### Features

* **agent:** opencode-local run j-3a2fa50eb5494a6a ([5f91d21](https://github.com/dryvist/ansible-proxmox-ai/commit/5f91d219c6916e11e9d684bfdc94fbfed5de69ff))
* **phoenix_docker:** keep 30 days of traces ([#2292](https://github.com/dryvist/ansible-proxmox-ai/issues/2292)) ([9b647d8](https://github.com/dryvist/ansible-proxmox-ai/commit/9b647d8eade65258517953fa9f3b9a778ace8bbf))


### Bug Fixes

* **ci:** give Role Self-Checks fifteen minutes on pull requests ([#2294](https://github.com/dryvist/ansible-proxmox-ai/issues/2294)) ([e860e61](https://github.com/dryvist/ansible-proxmox-ai/commit/e860e616eefc94e11899e7438a85c30a76650882))
* **hermes_agent:** update Hermes Agent to 0.23.0 ([#2281](https://github.com/dryvist/ansible-proxmox-ai/issues/2281)) ([d50fc8f](https://github.com/dryvist/ansible-proxmox-ai/commit/d50fc8f1c3e69872416629021919fc9ca826f636))
* **llm_router:** overlap untrusted-content chunks and pin the cancellation cleanup ([#2296](https://github.com/dryvist/ansible-proxmox-ai/issues/2296)) ([5f91d21](https://github.com/dryvist/ansible-proxmox-ai/commit/5f91d219c6916e11e9d684bfdc94fbfed5de69ff))

## [2.38.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.38.0...v2.38.1) (2026-11-09)


### Bug Fixes

* **llm_router:** probe only the Studio model the Studio serves ([#2266](https://github.com/dryvist/ansible-proxmox-ai/issues/2266)) ([4df0ca7](https://github.com/dryvist/ansible-proxmox-ai/commit/4df0ca791b017e7dea45574efa770c17fc2d1322))

## [2.38.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.37.0...v2.38.0) (2026-11-09)


### Features

* **llm_router:** add a local-only router key for the sandbox's opencode-local tool ([#2273](https://github.com/dryvist/ansible-proxmox-ai/issues/2273)) ([566dc8d](https://github.com/dryvist/ansible-proxmox-ai/commit/566dc8df1274bf427a6ea506c3a32f11c42df6e0))


### Bug Fixes

* **deps:** update homelab-contracts to v5.58.1 ([#2280](https://github.com/dryvist/ansible-proxmox-ai/issues/2280)) ([ff8bf1e](https://github.com/dryvist/ansible-proxmox-ai/commit/ff8bf1e3001e9d73c80f2d771481f18bf7ec6e68))
* **hermes_agent:** clean check mode for the Node unpack and a fabric_watchdog tag ([#2277](https://github.com/dryvist/ansible-proxmox-ai/issues/2277)) ([1cd925e](https://github.com/dryvist/ansible-proxmox-ai/commit/1cd925e2654e2707c4e2e993d35bce0f21532b7f))
* **tests:** keep registry names out of the credential canary test ([#2276](https://github.com/dryvist/ansible-proxmox-ai/issues/2276)) ([7d0898e](https://github.com/dryvist/ansible-proxmox-ai/commit/7d0898e11152fb0766653cd2d3a3ec282dabcb7f))

## [2.37.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.36.0...v2.37.0) (2026-11-09)


### Features

* **hermes_agent:** manage the credential canary for the single Slack socket ([#2272](https://github.com/dryvist/ansible-proxmox-ai/issues/2272)) ([6b2844c](https://github.com/dryvist/ansible-proxmox-ai/commit/6b2844c5cc50d5af997b1a4482381a59ec42568b))


### Bug Fixes

* **hermes_agent:** probe the gateway API path the pinned Hermes serves ([#2267](https://github.com/dryvist/ansible-proxmox-ai/issues/2267)) ([be6a549](https://github.com/dryvist/ansible-proxmox-ai/commit/be6a549d95c5741c2f74c37f499b2b3d6dab7f19))

## [2.36.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.35.2...v2.36.0) (2026-11-09)


### Features

* **dify_docker:** update existing catalog apps in place when asked ([#2259](https://github.com/dryvist/ansible-proxmox-ai/issues/2259)) ([11b91c4](https://github.com/dryvist/ansible-proxmox-ai/commit/11b91c4f877e75955b3b418baef623515696d2b7))
* **fabric_watchdog:** print one line per Hermes cron run ([#2262](https://github.com/dryvist/ansible-proxmox-ai/issues/2262)) ([5ab0708](https://github.com/dryvist/ansible-proxmox-ai/commit/5ab0708f06a1a132e5d4ac7134c4313e84cc10c6))
* **llm_router:** serve the Hermes cron fleet on the tier-2 local lane ([#2246](https://github.com/dryvist/ansible-proxmox-ai/issues/2246)) ([4af7850](https://github.com/dryvist/ansible-proxmox-ai/commit/4af78507db5b8c18b35e4c2e881b3badace61684))


### Bug Fixes

* **dify_docker:** pin the catalog with LLM node context ([#2260](https://github.com/dryvist/ansible-proxmox-ai/issues/2260)) ([69220d0](https://github.com/dryvist/ansible-proxmox-ai/commit/69220d0180ff53ab01d197f398cbdab7d3b4eb53))
* **dify_docker:** wait for the Dify API before the setup check ([#2252](https://github.com/dryvist/ansible-proxmox-ai/issues/2252)) ([ff13644](https://github.com/dryvist/ansible-proxmox-ai/commit/ff136447af4c0af27fefdc5cdab1dd495173cff4))
* **llm_gpu_serving:** require the sum of co-resident reserves to fit outside vLLM ([#2254](https://github.com/dryvist/ansible-proxmox-ai/issues/2254)) ([c4c295b](https://github.com/dryvist/ansible-proxmox-ai/commit/c4c295b9532d1526ca057907cb5d2bb8f1c0b7f3))
* **llm_router:** check tier-2 Hermes keys against their local scope ([#2256](https://github.com/dryvist/ansible-proxmox-ai/issues/2256)) ([b0bfbc9](https://github.com/dryvist/ansible-proxmox-ai/commit/b0bfbc9c7edfa4a878cb4a9a974aaea620012cf9))
* **llm_router:** stop background health checks on every paid or subscription deployment ([#2257](https://github.com/dryvist/ansible-proxmox-ai/issues/2257)) ([4819176](https://github.com/dryvist/ansible-proxmox-ai/commit/481917617311b4327ce72c2da1f9b476715f9606))
* **vllm_serving:** cap the RTX 6000 medium batch at 8,192 tokens ([#2255](https://github.com/dryvist/ansible-proxmox-ai/issues/2255)) ([c5894dc](https://github.com/dryvist/ansible-proxmox-ai/commit/c5894dceb62f5eae681840ced5ced5216e2acbfb))

## [2.35.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.35.1...v2.35.2) (2026-11-09)


### Bug Fixes

* **llm_gpu_serving:** render batched-token and chunked-prefill flags in the GPU unit ([#2248](https://github.com/dryvist/ansible-proxmox-ai/issues/2248)) ([47781ae](https://github.com/dryvist/ansible-proxmox-ai/commit/47781ae0453d8ec6b01cefbbc8333ecba0f25a31))
* **llm_router:** give the untrusted classifier a 30 s chunk timeout ([#2245](https://github.com/dryvist/ansible-proxmox-ai/issues/2245)) ([765b1c9](https://github.com/dryvist/ansible-proxmox-ai/commit/765b1c982d705cc068e5391d3df32280211ca06d))

## [2.35.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.35.0...v2.35.1) (2026-11-09)


### Bug Fixes

* **dify_docker:** correct the catalog manifest checksum pin ([#2243](https://github.com/dryvist/ansible-proxmox-ai/issues/2243)) ([48f0b8e](https://github.com/dryvist/ansible-proxmox-ai/commit/48f0b8efa502db219f5384b7a4194d887cf6b82d))
* **llm_router:** render the small lane's endpoint as one lower-case api_base ([72a6b10](https://github.com/dryvist/ansible-proxmox-ai/commit/72a6b1048e6cb4b265433a33dcf61c54ee7b28f4))
* **llm_router:** render the small lane's endpoint as one lower-case api_base ([#2235](https://github.com/dryvist/ansible-proxmox-ai/issues/2235)) ([72a6b10](https://github.com/dryvist/ansible-proxmox-ai/commit/72a6b1048e6cb4b265433a33dcf61c54ee7b28f4))
* **vllm_serving:** cap the RTX 6000 Qwen profile at 16 sequences ([#2239](https://github.com/dryvist/ansible-proxmox-ai/issues/2239)) ([b079435](https://github.com/dryvist/ansible-proxmox-ai/commit/b079435a59b4c7a6830085271fa5740e380b3dea))

## [2.35.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.34.0...v2.35.0) (2026-11-09)


### Features

* **vllm:** tune medium profile concurrency ([#2232](https://github.com/dryvist/ansible-proxmox-ai/issues/2232)) ([900142c](https://github.com/dryvist/ansible-proxmox-ai/commit/900142cc403dc7b294a2504c739db3ac5f1c4071))


### Bug Fixes

* **dify_docker:** dispatch rotation webhooks to the internal nginx through the SSRF proxy ([57bf8a5](https://github.com/dryvist/ansible-proxmox-ai/commit/57bf8a50383c97766476aecdef174a01d129f2bc))
* **dify_docker:** send rotation webhooks to the internal nginx ([#2236](https://github.com/dryvist/ansible-proxmox-ai/issues/2236)) ([57bf8a5](https://github.com/dryvist/ansible-proxmox-ai/commit/57bf8a50383c97766476aecdef174a01d129f2bc))

## [2.34.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.33.1...v2.34.0) (2026-11-09)


### Features

* **dify_docker:** pin the stack to Dify 1.19.0 and assert Compose 2.35.0+ ([#2214](https://github.com/dryvist/ansible-proxmox-ai/issues/2214)) ([8f58f33](https://github.com/dryvist/ansible-proxmox-ai/commit/8f58f3329433ade40d877f3b5909b8c258cbe477))
* **llm_router:** serve medium at the native 262,144-token context on the Pro6000 leg ([#2220](https://github.com/dryvist/ansible-proxmox-ai/issues/2220)) ([2aad20c](https://github.com/dryvist/ansible-proxmox-ai/commit/2aad20c1d5cec799ce7c64103c2969ef4cb5bbda))


### Bug Fixes

* **dify_docker:** give the API the public console URLs so sign-in keeps its session ([#2226](https://github.com/dryvist/ansible-proxmox-ai/issues/2226)) ([0004e69](https://github.com/dryvist/ansible-proxmox-ai/commit/0004e69f16d8cfbe0bd7b798f41f3035c645c66e))
* **hermes_agent:** run one Slack socket per identity ([#2211](https://github.com/dryvist/ansible-proxmox-ai/issues/2211)) ([5e4e3d6](https://github.com/dryvist/ansible-proxmox-ai/commit/5e4e3d659355831cdeaf694dcf036799f07c834d))
* **llm_router:** classify long untrusted requests in chunks ([#2219](https://github.com/dryvist/ansible-proxmox-ai/issues/2219)) ([6df2a78](https://github.com/dryvist/ansible-proxmox-ai/commit/6df2a781fef662ce3ebc1c5d781558fee687bee8))

## [2.33.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.33.0...v2.33.1) (2026-11-08)


### Bug Fixes

* **llm_router:** disable background health checks on OpenCode Go deployments ([#2216](https://github.com/dryvist/ansible-proxmox-ai/issues/2216)) ([115c406](https://github.com/dryvist/ansible-proxmox-ai/commit/115c4064d1e589d9b76a6c7a3a6c08403d81962e))
* **llm_router:** stop background probes on OpenCode Go deployments ([115c406](https://github.com/dryvist/ansible-proxmox-ai/commit/115c4064d1e589d9b76a6c7a3a6c08403d81962e))

## [2.33.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.32.0...v2.33.0) (2026-11-08)


### Features

* **hermes_agent:** join the shared Slack member list with each identity's own ([#2200](https://github.com/dryvist/ansible-proxmox-ai/issues/2200)) ([bc81683](https://github.com/dryvist/ansible-proxmox-ai/commit/bc8168392340496bbff0e8ee7e0f3deabb801627))
* **llm_router:** add the openhands virtual key ([#2202](https://github.com/dryvist/ansible-proxmox-ai/issues/2202)) ([09be001](https://github.com/dryvist/ansible-proxmox-ai/commit/09be0016c228267bf9e559bfbaa8d21ca7b9c476))


### Bug Fixes

* **dify_docker:** match the Dify 1.18 webhook and schedule trigger types ([#2205](https://github.com/dryvist/ansible-proxmox-ai/issues/2205)) ([2019eea](https://github.com/dryvist/ansible-proxmox-ai/commit/2019eea327a57d35b83a03311430a9aa59a2082b))
* **openbao_secrets:** fetch apps/openhands only behind llm_router_openhands_key_enabled ([#2203](https://github.com/dryvist/ansible-proxmox-ai/issues/2203)) ([a634d0c](https://github.com/dryvist/ansible-proxmox-ai/commit/a634d0cc18ba7250db60b895f7633e87e3cd2d1d))

## [2.32.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.31.1...v2.32.0) (2026-11-08)


### Features

* **agentgateway_docker:** route each published Dify agent by name ([#2197](https://github.com/dryvist/ansible-proxmox-ai/issues/2197)) ([db860fe](https://github.com/dryvist/ansible-proxmox-ai/commit/db860fe0f64cedb7596456f2032f7da36e7fbd4c))
* **dify_docker:** publish catalog apps as MCP servers ([#2190](https://github.com/dryvist/ansible-proxmox-ai/issues/2190)) ([5f97764](https://github.com/dryvist/ansible-proxmox-ai/commit/5f97764e422e1c699f17b3ed5309d16c9b21a313))


### Bug Fixes

* **llm_router:** give the 4080 lane's admission probe a 30 s timeout ([#2195](https://github.com/dryvist/ansible-proxmox-ai/issues/2195)) ([360d22b](https://github.com/dryvist/ansible-proxmox-ai/commit/360d22b3fc539b38a5ce95993cac97c13ff24ef7))
* **llm_router:** let priority teams allow the MCP groups their keys declare ([#2192](https://github.com/dryvist/ansible-proxmox-ai/issues/2192)) ([04ed729](https://github.com/dryvist/ansible-proxmox-ai/commit/04ed7293d807f8fd9cc5c1fea069eb12b98c2270))

## [2.31.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.31.0...v2.31.1) (2026-11-08)


### Bug Fixes

* **hermes_agent:** read Donna's platform app token only as a fallback ([#2187](https://github.com/dryvist/ansible-proxmox-ai/issues/2187)) ([852a876](https://github.com/dryvist/ansible-proxmox-ai/commit/852a876e03db934e8689e8526b19264957268c2e))
* **llm_router:** keep the primary capability while its route group renders ([#2184](https://github.com/dryvist/ansible-proxmox-ai/issues/2184)) ([b499f35](https://github.com/dryvist/ansible-proxmox-ai/commit/b499f3571f0bb433b16baac541aee3d2f8d4c6bd))

## [2.31.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.30.4...v2.31.0) (2026-11-08)


### Features

* **dify_docker:** import catalog entries in named slices ([#2182](https://github.com/dryvist/ansible-proxmox-ai/issues/2182)) ([111a2ab](https://github.com/dryvist/ansible-proxmox-ai/commit/111a2abb80e406cd62558c7c6c811d0013129979))
* **dify_docker:** wire the rotation to each agent's webhook trigger ([#2174](https://github.com/dryvist/ansible-proxmox-ai/issues/2174)) ([7a7f38c](https://github.com/dryvist/ansible-proxmox-ai/commit/7a7f38cadc6fed88f58429c63c978a1289ef9f20))


### Bug Fixes

* **dify_docker:** require the default model among Dify's chat roles ([#2186](https://github.com/dryvist/ansible-proxmox-ai/issues/2186)) ([6dc432f](https://github.com/dryvist/ansible-proxmox-ai/commit/6dc432f1b946cf25534e2c8ac00052a8fefa2176))
* **dify_docker:** wire the rotation only in the slice that imports it ([#2183](https://github.com/dryvist/ansible-proxmox-ai/issues/2183)) ([796ebe2](https://github.com/dryvist/ansible-proxmox-ai/commit/796ebe288fe7ddcd6d457826d0e623b3821e3512))


### Performance

* **dify_docker:** cap the agent app id lookup at two pages ([#2177](https://github.com/dryvist/ansible-proxmox-ai/issues/2177)) ([a094844](https://github.com/dryvist/ansible-proxmox-ai/commit/a094844b0e132d8fa3e53772d1f28400239628b5))

## [2.30.4](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.30.3...v2.30.4) (2026-11-08)


### Bug Fixes

* **dify_docker:** carry the controller connection on a block around the key seed ([#2167](https://github.com/dryvist/ansible-proxmox-ai/issues/2167)) ([ebb6eee](https://github.com/dryvist/ansible-proxmox-ai/commit/ebb6eee3abfd19c4f9c16df94624b1435736ef94))
* **dify_docker:** take validate_certs for the agent app key reads from a role default ([#2169](https://github.com/dryvist/ansible-proxmox-ai/issues/2169)) ([1bd60c9](https://github.com/dryvist/ansible-proxmox-ai/commit/1bd60c9e75b1cd9392dda9d379224b4ce3a88269))
* **llm_router:** resolve claude-ocg trust through the Claude Code caller ([#2170](https://github.com/dryvist/ansible-proxmox-ai/issues/2170)) ([1e16079](https://github.com/dryvist/ansible-proxmox-ai/commit/1e16079ea5f1d34a8dad38ccf8ee4c3b6167edd0))
* **llm_router:** skip a GPU member the router reaches through another tier ([#2176](https://github.com/dryvist/ansible-proxmox-ai/issues/2176)) ([232c6e5](https://github.com/dryvist/ansible-proxmox-ai/commit/232c6e57f1d00883fb0c4322015c53e02fb386a3))
* **llm_router:** skip a virtual key whose model scope is empty ([#2168](https://github.com/dryvist/ansible-proxmox-ai/issues/2168)) ([27553dd](https://github.com/dryvist/ansible-proxmox-ai/commit/27553dddaed827a2132dcbb302b2d88e626709fe))
* **llm-models:** order the co-resident small models after the small lane ([#2172](https://github.com/dryvist/ansible-proxmox-ai/issues/2172)) ([00af674](https://github.com/dryvist/ansible-proxmox-ai/commit/00af674ec79323d9f786990f7196ead45795872a))

## [2.30.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.30.2...v2.30.3) (2026-11-08)


### Bug Fixes

* **dify_docker:** accept an already-listed credential in the model list ([#2156](https://github.com/dryvist/ansible-proxmox-ai/issues/2156)) ([ccbe7d3](https://github.com/dryvist/ansible-proxmox-ai/commit/ccbe7d39ef1c623e1fea6abeee3f02c319f6b531))
* **llama_cpp:** wait for model loads before checking residency ([#2164](https://github.com/dryvist/ansible-proxmox-ai/issues/2164)) ([73bb15e](https://github.com/dryvist/ansible-proxmox-ai/commit/73bb15e40e0a322e1a46c055161fa0a8cf2c30f4))

## [2.30.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.30.1...v2.30.2) (2026-11-08)


### Bug Fixes

* **llama_cpp:** make the restart handler notifiable ([#2152](https://github.com/dryvist/ansible-proxmox-ai/issues/2152)) ([79a293a](https://github.com/dryvist/ansible-proxmox-ai/commit/79a293ad90f1f2ee9055a9dac561380e7b5444be))
* **llm_router:** fail clearly unless exactly one primary is enabled ([#2154](https://github.com/dryvist/ansible-proxmox-ai/issues/2154)) ([3e08133](https://github.com/dryvist/ansible-proxmox-ai/commit/3e08133d3e12ae66c7da3decaf00ba3cb6902b7a))

## [2.30.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.30.0...v2.30.1) (2026-11-08)


### Bug Fixes

* **llm_router:** collapse and rebuild duplicate serving-host pins ([#2150](https://github.com/dryvist/ansible-proxmox-ai/issues/2150)) ([ed4d4cc](https://github.com/dryvist/ansible-proxmox-ai/commit/ed4d4cc048869c9febacf60bbfb8d0a113973386))

## [2.30.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.29.1...v2.30.0) (2026-11-08)


### Features

* **dify_docker:** update and publish changed catalog apps ([#2139](https://github.com/dryvist/ansible-proxmox-ai/issues/2139)) ([3b265a7](https://github.com/dryvist/ansible-proxmox-ai/commit/3b265a76ca07b812aabd3b2eac516abfc05d06c9))
* **hermes:** read Pepper and Donna credentials from vendor paths ([#2135](https://github.com/dryvist/ansible-proxmox-ai/issues/2135)) ([010d13b](https://github.com/dryvist/ansible-proxmox-ai/commit/010d13bac40cce8dfac6bf6b5cd2418df1bef45e))


### Bug Fixes

* **dify_docker:** create model credentials when Dify reports a null id ([#2147](https://github.com/dryvist/ansible-proxmox-ai/issues/2147)) ([7a8d7b6](https://github.com/dryvist/ansible-proxmox-ai/commit/7a8d7b666d03f07072ac6704f1d13b64e2d68bc6))
* **dify_docker:** give the plugin daemon storage to its uid ([#2145](https://github.com/dryvist/ansible-proxmox-ai/issues/2145)) ([0740ba4](https://github.com/dryvist/ansible-proxmox-ai/commit/0740ba464f56448af5ca308b5e2600d5e6c2f802))
* **dify_docker:** keep private DSL requests off ambient proxies ([#2141](https://github.com/dryvist/ansible-proxmox-ai/issues/2141)) ([0738a0c](https://github.com/dryvist/ansible-proxmox-ai/commit/0738a0c2377cba247a159003379c27298af45ffb))
* **dify_docker:** lowercase the Weaviate pre-upgrade backup id ([#2138](https://github.com/dryvist/ansible-proxmox-ai/issues/2138)) ([6d6bec2](https://github.com/dryvist/ansible-proxmox-ai/commit/6d6bec2f7fc534d780f82787b6eadbbb479c1eaa))
* **dify_docker:** offer router capability roles as Dify models ([#2134](https://github.com/dryvist/ansible-proxmox-ai/issues/2134)) ([a01bf45](https://github.com/dryvist/ansible-proxmox-ai/commit/a01bf45499342217bb87f86b77b9630b67f6d7ce))
* **dify_docker:** take a cold Weaviate backup when it holds no collections ([#2144](https://github.com/dryvist/ansible-proxmox-ai/issues/2144)) ([07052d0](https://github.com/dryvist/ansible-proxmox-ai/commit/07052d013f083fd8d27bc19c4e74a183c43c7440))
* **llm_router:** replace a stale serving-host pin ([#2142](https://github.com/dryvist/ansible-proxmox-ai/issues/2142)) ([f47ddd3](https://github.com/dryvist/ansible-proxmox-ai/commit/f47ddd30b3992a3aa1d4af7dcebbb0cd4928f9a1))

## [2.29.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.29.0...v2.29.1) (2026-11-07)


### Bug Fixes

* **hermes:** read the summary cron prompt from the catalog ([#2132](https://github.com/dryvist/ansible-proxmox-ai/issues/2132)) ([d000ca7](https://github.com/dryvist/ansible-proxmox-ai/commit/d000ca77c422666bd9cf88cfb0b5529c39f86912))
* **laya_systemone:** require the card at start and in the converge ([#2129](https://github.com/dryvist/ansible-proxmox-ai/issues/2129)) ([d0e43cc](https://github.com/dryvist/ansible-proxmox-ai/commit/d0e43cc4088ca8b6738fd9950ba914a96661afa5))
* **model-policy:** check the router against served weights ([#2125](https://github.com/dryvist/ansible-proxmox-ai/issues/2125)) ([5838420](https://github.com/dryvist/ansible-proxmox-ai/commit/5838420042213bb2a161f0f3ca7e48f81c72ecd8))

## [2.29.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.28.0...v2.29.0) (2026-11-07)


### Features

* **llm-models:** serve the small baseline on the 4080 lane ([#2128](https://github.com/dryvist/ansible-proxmox-ai/issues/2128)) ([9022ee4](https://github.com/dryvist/ansible-proxmox-ai/commit/9022ee40dfdc17460b72d0b6aeeb563c6e3c4ef4))

## [2.28.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.27.0...v2.28.0) (2026-11-07)


### Features

* **llm-router:** enable the 4080 and the Studio small fallback ([#2119](https://github.com/dryvist/ansible-proxmox-ai/issues/2119)) ([bbb963b](https://github.com/dryvist/ansible-proxmox-ai/commit/bbb963bba4126ae99b7bef1ac708770e92e2e8ec))

## [2.27.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.26.0...v2.27.0) (2026-11-07)


### Features

* **hermes:** mint Pepper's evidence token at each refresh ([#2121](https://github.com/dryvist/ansible-proxmox-ai/issues/2121)) ([e2cabbf](https://github.com/dryvist/ansible-proxmox-ai/commit/e2cabbf463c084d2ade127041260f697373cdd9f))

## [2.26.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.25.0...v2.26.0) (2026-11-07)


### Features

* **hermes:** add gates for a local-only profile ([#2111](https://github.com/dryvist/ansible-proxmox-ai/issues/2111)) ([d53e218](https://github.com/dryvist/ansible-proxmox-ai/commit/d53e218c9e6b66a51992132b8073e9acba06f256))

## [2.25.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.24.0...v2.25.0) (2026-11-07)


### Features

* **phoenix_docker:** update the Phoenix image to version-21.0.0 ([#2112](https://github.com/dryvist/ansible-proxmox-ai/issues/2112)) ([6ce485e](https://github.com/dryvist/ansible-proxmox-ai/commit/6ce485e6e9affb36ed823491c306937afce1ba0b))

## [2.24.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.23.2...v2.24.0) (2026-11-07)


### Features

* **dify-docker:** read imports from the catalog manifest ([#2107](https://github.com/dryvist/ansible-proxmox-ai/issues/2107)) ([31a104f](https://github.com/dryvist/ansible-proxmox-ai/commit/31a104f31ed5376ea4e206bde3978daa788ff005))

## [2.23.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.23.1...v2.23.2) (2026-11-07)


### Bug Fixes

* **llm-router:** pin effort for CI aliases ([#2104](https://github.com/dryvist/ansible-proxmox-ai/issues/2104)) ([5c5ef68](https://github.com/dryvist/ansible-proxmox-ai/commit/5c5ef68331dbec74a2404c458331976932273adb))

## [2.23.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.23.0...v2.23.1) (2026-11-07)


### Bug Fixes

* **load:** consume the pinned catalog request prompt ([6b23918](https://github.com/dryvist/ansible-proxmox-ai/commit/6b2391805f4e77536f0d5819cbef3de0df7e52dc))
* **load:** read the tier-2 request prompt from the catalog ([#2098](https://github.com/dryvist/ansible-proxmox-ai/issues/2098)) ([6b23918](https://github.com/dryvist/ansible-proxmox-ai/commit/6b2391805f4e77536f0d5819cbef3de0df7e52dc))

## [2.23.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.22.0...v2.23.0) (2026-11-07)


### Features

* **langfuse:** reconcile native evaluation resources ([#2073](https://github.com/dryvist/ansible-proxmox-ai/issues/2073)) ([d0f79ae](https://github.com/dryvist/ansible-proxmox-ai/commit/d0f79aefd2eef82a32aed207214e0781861ee364))
* **llm-router:** tag every run with agent, tier, privacy class, model and accelerator ([#2075](https://github.com/dryvist/ansible-proxmox-ai/issues/2075)) ([94088b9](https://github.com/dryvist/ansible-proxmox-ai/commit/94088b965d3217ee7f257664077bfe6507237ce8))


### Bug Fixes

* **router:** default shared routing to zdr groups ([#2067](https://github.com/dryvist/ansible-proxmox-ai/issues/2067)) ([48bec76](https://github.com/dryvist/ansible-proxmox-ai/commit/48bec76ae487cde1e0b2af988b9c36999c6a47d9))

## [2.22.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.21.0...v2.22.0) (2026-11-07)


### Features

* **agentgateway:** route named agents with peer allowlists ([#2052](https://github.com/dryvist/ansible-proxmox-ai/issues/2052)) ([a7ba602](https://github.com/dryvist/ansible-proxmox-ai/commit/a7ba6020dc7339efcfbb79a6f076126d7c202138))
* **clickhouse:** add an OpenTelemetry Collector for span and service-graph metrics ([#2065](https://github.com/dryvist/ansible-proxmox-ai/issues/2065)) ([dacd7b2](https://github.com/dryvist/ansible-proxmox-ai/commit/dacd7b25c126b5f27b4485490ec945ddbfa38ebb))
* **clickhouse:** add token counts to the wall recent activity view ([#2058](https://github.com/dryvist/ansible-proxmox-ai/issues/2058)) ([a6f4bd4](https://github.com/dryvist/ansible-proxmox-ai/commit/a6f4bd4997ab9191abe1ed83c442c153562fc4db))
* **dify_docker:** export native run telemetry with full sampling ([#2063](https://github.com/dryvist/ansible-proxmox-ai/issues/2063)) ([080d068](https://github.com/dryvist/ansible-proxmox-ai/commit/080d0684caa396485c39577a93e9423f740aa667))
* **dify:** configure batch workflow runtime ([#2048](https://github.com/dryvist/ansible-proxmox-ai/issues/2048)) ([fe651eb](https://github.com/dryvist/ansible-proxmox-ai/commit/fe651ebb8b370285c6c95d68816ba09491460a03))
* **hermes:** add the local-only Pepper project manager identity ([#2064](https://github.com/dryvist/ansible-proxmox-ai/issues/2064)) ([e1c131e](https://github.com/dryvist/ansible-proxmox-ai/commit/e1c131ef5d32063c038c3c071ad0775eca42aa8d))
* **hindsight:** enable native consolidation through inventory ([#2060](https://github.com/dryvist/ansible-proxmox-ai/issues/2060)) ([80054cd](https://github.com/dryvist/ansible-proxmox-ai/commit/80054cd9296f439b6a4418ef53291e4403f386ed))
* **llm-router:** enable Studio local candidates ([#2053](https://github.com/dryvist/ansible-proxmox-ai/issues/2053)) ([72cd4e8](https://github.com/dryvist/ansible-proxmox-ai/commit/72cd4e87bcd13c7ecbcdffebf99fe4ae49d8b242))
* **router:** configure priority teams and deployment entries ([#2055](https://github.com/dryvist/ansible-proxmox-ai/issues/2055)) ([f46f87e](https://github.com/dryvist/ansible-proxmox-ai/commit/f46f87e0b8044627186860cca94862f5bc48b612))
* scope Home Assistant router access ([#2069](https://github.com/dryvist/ansible-proxmox-ai/issues/2069)) ([5903ac4](https://github.com/dryvist/ansible-proxmox-ai/commit/5903ac4a571863f0160dd82c992ad5f73222ce30))


### Bug Fixes

* **dify_docker:** configure workflow visibility and step limits ([#2059](https://github.com/dryvist/ansible-proxmox-ai/issues/2059)) ([eaec927](https://github.com/dryvist/ansible-proxmox-ai/commit/eaec9273ee93ea65ec1780e3d8465f649d53dada))
* **llm_router:** reconcile MCP server grants with profile permissions ([#2046](https://github.com/dryvist/ansible-proxmox-ai/issues/2046)) ([e902923](https://github.com/dryvist/ansible-proxmox-ai/commit/e9029238a6a97e8f045ed4ecbae3e92da7f682ff))
* **model-policy:** enforce upstream creation dates for model admission ([#2054](https://github.com/dryvist/ansible-proxmox-ai/issues/2054)) ([5bb86b5](https://github.com/dryvist/ansible-proxmox-ai/commit/5bb86b5be8755e6b893b0a738a394a8ac3678fb8))
* **openbao_secrets:** read the Grafana router key from its own bucket ([#2062](https://github.com/dryvist/ansible-proxmox-ai/issues/2062)) ([dd04d6b](https://github.com/dryvist/ansible-proxmox-ai/commit/dd04d6b22acc53de7bfdba766e74288dcd2fc11d))

## [2.21.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.20.5...v2.21.0) (2026-11-06)


### Features

* **hermes_agent:** add authorized A2A peers derived from the roster ([#2044](https://github.com/dryvist/ansible-proxmox-ai/issues/2044)) ([c817b43](https://github.com/dryvist/ansible-proxmox-ai/commit/c817b4377a8bc6e8fb3d0cf61153ce0a399d5362))
* **llm_router:** add grafana app router key ([#2041](https://github.com/dryvist/ansible-proxmox-ai/issues/2041)) ([9246a10](https://github.com/dryvist/ansible-proxmox-ai/commit/9246a1009554a0036b8584fef18902012e9e3b3b))
* **llm_router:** add langflow app key and Langflow router config ([#2036](https://github.com/dryvist/ansible-proxmox-ai/issues/2036)) ([4d46b1e](https://github.com/dryvist/ansible-proxmox-ai/commit/4d46b1e79adc99ce75f8a9b855b6ac70311ce3ce))
* support llama router preset profiles ([#2034](https://github.com/dryvist/ansible-proxmox-ai/issues/2034)) ([d829470](https://github.com/dryvist/ansible-proxmox-ai/commit/d82947091f97d2eb40fa5b60f00a45111e850bc2))


### Bug Fixes

* **hermes_agent:** align eval profile models with its review-local key ([#2043](https://github.com/dryvist/ansible-proxmox-ai/issues/2043)) ([a060f47](https://github.com/dryvist/ansible-proxmox-ai/commit/a060f47494c4bf74a0048cab43d74574c9730876))
* **router:** classify complete bounded request text ([#2039](https://github.com/dryvist/ansible-proxmox-ai/issues/2039)) ([a70a245](https://github.com/dryvist/ansible-proxmox-ai/commit/a70a24590a768c694b0b9637643d599da72a5a31))

## [2.20.5](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.20.4...v2.20.5) (2026-11-06)


### Bug Fixes

* account for grouped router matrix entries ([#2035](https://github.com/dryvist/ansible-proxmox-ai/issues/2035)) ([8c20d03](https://github.com/dryvist/ansible-proxmox-ai/commit/8c20d03b713c33095031478f8d30cd2b063bc120))
* **llm_router:** keep Donna private work on local-only routes ([#2045](https://github.com/dryvist/ansible-proxmox-ai/issues/2045)) ([8ab9dd7](https://github.com/dryvist/ansible-proxmox-ai/commit/8ab9dd77842d3e38283e09862d29debde0ead47f))

## [2.20.4](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.20.3...v2.20.4) (2026-11-06)


### Bug Fixes

* **llm_router:** give local Hatchet worker keys the direct inference routes ([#2028](https://github.com/dryvist/ansible-proxmox-ai/issues/2028)) ([f0a134c](https://github.com/dryvist/ansible-proxmox-ai/commit/f0a134ca09b35d16cd0cdd91bb1c523cd63a020f))

## [2.20.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.20.2...v2.20.3) (2026-11-05)


### Bug Fixes

* **hermes_agent:** claim the model-catalog cache directory for the runtime user ([#2025](https://github.com/dryvist/ansible-proxmox-ai/issues/2025)) ([d74badf](https://github.com/dryvist/ansible-proxmox-ai/commit/d74badfa28ee6ad0a9ce20ccdd71aaa72281c3c4))

## [2.20.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.20.1...v2.20.2) (2026-11-05)


### Bug Fixes

* **llm_router:** seed keys only when the alias is absent ([#2021](https://github.com/dryvist/ansible-proxmox-ai/issues/2021)) ([f3a41b6](https://github.com/dryvist/ansible-proxmox-ai/commit/f3a41b69e0d9df7b6428ae468c14f12116b21068))

## [2.20.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.20.0...v2.20.1) (2026-11-05)


### Bug Fixes

* **langfuse_docker:** size database connection pools ([#2019](https://github.com/dryvist/ansible-proxmox-ai/issues/2019)) ([2452125](https://github.com/dryvist/ansible-proxmox-ai/commit/2452125e41459d42a27bcad3e26fd347a28dc65a))

## [2.20.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.19.0...v2.20.0) (2026-11-05)


### Features

* **llm_router:** publish the GPU fill router key to apps ([#2016](https://github.com/dryvist/ansible-proxmox-ai/issues/2016)) ([c101050](https://github.com/dryvist/ansible-proxmox-ai/commit/c101050a8b9c23601b56167bbbcfc007adc24d27))

## [2.19.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.18.0...v2.19.0) (2026-11-05)


### Features

* **llm_router:** add the recorder-medium local-only role ([#2012](https://github.com/dryvist/ansible-proxmox-ai/issues/2012)) ([52d18ad](https://github.com/dryvist/ansible-proxmox-ai/commit/52d18adb5002eafaae7c33e3791159c47118f1f2))

## [2.18.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.17.0...v2.18.0) (2026-11-05)


### Features

* **dify_docker:** fetch private agent DSLs with a bearer token ([#2008](https://github.com/dryvist/ansible-proxmox-ai/issues/2008)) ([f3fdde5](https://github.com/dryvist/ansible-proxmox-ai/commit/f3fdde5f391a9773e58ba7baee76fd2b13fba5fe))
* **dify_docker:** import five more agent DSLs from a refreshed pin ([#2007](https://github.com/dryvist/ansible-proxmox-ai/issues/2007)) ([0885750](https://github.com/dryvist/ansible-proxmox-ai/commit/0885750dc62c00779592d9e1408944bb58bba555))


### Bug Fixes

* **hermes:** create a missing Hindsight bank on converge ([#2009](https://github.com/dryvist/ansible-proxmox-ai/issues/2009)) ([392b824](https://github.com/dryvist/ansible-proxmox-ai/commit/392b8246dac52d9f5b4ebe3010ecc2d23115c2f4))
* **langfuse_docker:** keep the Postgres data dir owned by the container user ([#2005](https://github.com/dryvist/ansible-proxmox-ai/issues/2005)) ([df1222f](https://github.com/dryvist/ansible-proxmox-ai/commit/df1222f4d018dcdc4c8bd551cfdfac59dc51213d))

## [2.17.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.16.6...v2.17.0) (2026-11-05)


### Features

* **hatchet:** add eval project and router key publishing ([#2002](https://github.com/dryvist/ansible-proxmox-ai/issues/2002)) ([05adb89](https://github.com/dryvist/ansible-proxmox-ai/commit/05adb8975ae3e5bf2a205586b98cefbfc04591f2))
* **hatchet:** publish eval Langfuse and router keys to apps/hatchet/eval ([05adb89](https://github.com/dryvist/ansible-proxmox-ai/commit/05adb8975ae3e5bf2a205586b98cefbfc04591f2))


### Bug Fixes

* **hermes_agent:** digest skips test senders and judges volume on hourly counts ([#1991](https://github.com/dryvist/ansible-proxmox-ai/issues/1991)) ([41842e0](https://github.com/dryvist/ansible-proxmox-ai/commit/41842e039ebdc2700f78b134ad389b362cc117fb))

## [2.16.6](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.16.5...v2.16.6) (2026-11-05)


### Bug Fixes

* **llm_router:** scope langfuse and dify keys to ZDR-only ([#1986](https://github.com/dryvist/ansible-proxmox-ai/issues/1986)) ([8c4c543](https://github.com/dryvist/ansible-proxmox-ai/commit/8c4c5436a856cfdddae04a681a22767d41caa38d))

## [2.16.5](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.16.4...v2.16.5) (2026-11-05)


### Bug Fixes

* **hermes_agent:** skip retired runner process steps when the account is absent ([#1998](https://github.com/dryvist/ansible-proxmox-ai/issues/1998)) ([83b2669](https://github.com/dryvist/ansible-proxmox-ai/commit/83b2669ec5c1fe12ac8b7e44ef5c18c1306916d5))

## [2.16.4](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.16.3...v2.16.4) (2026-11-05)


### Bug Fixes

* **hermes_agent:** run github-triage on the github-maint profile ([#1988](https://github.com/dryvist/ansible-proxmox-ai/issues/1988)) ([2ea948e](https://github.com/dryvist/ansible-proxmox-ai/commit/2ea948e3d6ca2e1c91321882604cf97b56e299f5))
* **llm_router:** clear local-only keys for repo content ([#1990](https://github.com/dryvist/ansible-proxmox-ai/issues/1990)) ([7e67875](https://github.com/dryvist/ansible-proxmox-ai/commit/7e67875297aaa70a35b491813d872454cbb6097a))

## [2.16.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.16.2...v2.16.3) (2026-11-05)


### Bug Fixes

* **llm_router:** limit training-tier groups to the sandbox key ([#1992](https://github.com/dryvist/ansible-proxmox-ai/issues/1992)) ([d84ffe6](https://github.com/dryvist/ansible-proxmox-ai/commit/d84ffe6d7186c2a70b0ecbb61776aec01a6a28ea))

## [2.16.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.16.1...v2.16.2) (2026-11-04)


### Bug Fixes

* **hermes_agent:** default the event relay off ([#1984](https://github.com/dryvist/ansible-proxmox-ai/issues/1984)) ([f55022c](https://github.com/dryvist/ansible-proxmox-ai/commit/f55022c3d8ab9b97cae2cdd616495e44e06bef7a))

## [2.16.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.16.0...v2.16.1) (2026-11-04)


### Bug Fixes

* **inventory:** assign legacy GPU guests from their own profile and require a writable model cache ([#1979](https://github.com/dryvist/ansible-proxmox-ai/issues/1979)) ([0e13caa](https://github.com/dryvist/ansible-proxmox-ai/commit/0e13caad5761e78c62b6b525953f44d74a506fc0))

## [2.16.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.15.0...v2.16.0) (2026-11-04)


### Features

* **agent:** autonomous zcode run j-0bbdce7ae13a4aca ([#1971](https://github.com/dryvist/ansible-proxmox-ai/issues/1971)) ([ea08ef3](https://github.com/dryvist/ansible-proxmox-ai/commit/ea08ef3e5bd9dc90fe2e1d03124c4d8f3c37688f))
* **agent:** zcode run j-0bbdce7ae13a4aca ([ea08ef3](https://github.com/dryvist/ansible-proxmox-ai/commit/ea08ef3e5bd9dc90fe2e1d03124c4d8f3c37688f))
* **agent:** zcode run j-576f0bea2c7c5c87 ([9455019](https://github.com/dryvist/ansible-proxmox-ai/commit/9455019310d653e4d7991a5ce5228f4c29db1047))
* **clickhouse_docker:** wall word-cloud and recent-activity feed ([#1934](https://github.com/dryvist/ansible-proxmox-ai/issues/1934)) ([b00a40f](https://github.com/dryvist/ansible-proxmox-ai/commit/b00a40f1291eb486816a2c2daf7ae7f6f72fbddc))
* **dify_docker:** import the agent DSLs into the console ([#1955](https://github.com/dryvist/ansible-proxmox-ai/issues/1955)) ([a2390bf](https://github.com/dryvist/ansible-proxmox-ai/commit/a2390bfb49f2a19591fd524049d45527aa688f9d))
* **dify-docker:** store a Dify app API key per agent app in OpenBao ([#1964](https://github.com/dryvist/ansible-proxmox-ai/issues/1964)) ([397b63e](https://github.com/dryvist/ansible-proxmox-ai/commit/397b63ea93c9448a66937748e061c64eb4ab4a98))
* **hermes_agent:** enable the event relay ([#1963](https://github.com/dryvist/ansible-proxmox-ai/issues/1963)) ([958dac8](https://github.com/dryvist/ansible-proxmox-ai/commit/958dac827d94ba9426b23a51f72aa131697e03a3))
* **hermes_agent:** enable the event relay ([#1965](https://github.com/dryvist/ansible-proxmox-ai/issues/1965)) ([30174d6](https://github.com/dryvist/ansible-proxmox-ai/commit/30174d68343cc304384e66778b225cb24277ea44))
* **hermes_agent:** schedule eight donna jobs with local delivery ([#1969](https://github.com/dryvist/ansible-proxmox-ai/issues/1969)) ([d4664fd](https://github.com/dryvist/ansible-proxmox-ai/commit/d4664fdc0534a6116f9e6baf5730c1b9f4530493))
* **openbao_secrets:** add one read path to an agent domain view ([#1952](https://github.com/dryvist/ansible-proxmox-ai/issues/1952)) ([2a8fc47](https://github.com/dryvist/ansible-proxmox-ai/commit/2a8fc47e11eb7364120adfc3757f28415046a783))


### Bug Fixes

* **clickhouse_docker:** derive wall feed from raw JSON, redefine changed views ([#1958](https://github.com/dryvist/ansible-proxmox-ai/issues/1958)) ([4a67729](https://github.com/dryvist/ansible-proxmox-ai/commit/4a677292bef42c5e10035b3a7128bb51e835e411))
* **clickhouse_docker:** report llm.gemini rows as the antigravity wall source ([#1970](https://github.com/dryvist/ansible-proxmox-ai/issues/1970)) ([2ceb996](https://github.com/dryvist/ansible-proxmox-ai/commit/2ceb996dc6e092561eae75d75ad60468c4666fc7))
* **clickhouse_docker:** restrict wall_reader to the wall VLAN subnet ([#1966](https://github.com/dryvist/ansible-proxmox-ai/issues/1966)) ([42cfc4d](https://github.com/dryvist/ansible-proxmox-ai/commit/42cfc4d0351796de841e4fff9da6d233166ae4d5))
* **hermes_agent:** add a per-profile memory bank setting ([#1973](https://github.com/dryvist/ansible-proxmox-ai/issues/1973)) ([e45583e](https://github.com/dryvist/ansible-proxmox-ai/commit/e45583e0fc93b2e9436f22247ce02dd1aa18ea61))
* **hermes_agent:** fail donna-owned jobs to the donna failure target ([#1975](https://github.com/dryvist/ansible-proxmox-ai/issues/1975)) ([3d0794d](https://github.com/dryvist/ansible-proxmox-ai/commit/3d0794da1994e7098dcea7577232b554a940fff6))
* **llm_router:** limit the donna key to local classes ([#1974](https://github.com/dryvist/ansible-proxmox-ai/issues/1974)) ([2f2efa0](https://github.com/dryvist/ansible-proxmox-ai/commit/2f2efa0567ecb47548871327ba1e0fe641667108))
* **openbao:** give one credential path its own secret domain ([#1956](https://github.com/dryvist/ansible-proxmox-ai/issues/1956)) ([043ddd3](https://github.com/dryvist/ansible-proxmox-ai/commit/043ddd36b4bdd5a0ff3007aa412fbf791bff1126))
* **openbao:** remove the unread ai/hermes/dify path from the hermes domain ([#1977](https://github.com/dryvist/ansible-proxmox-ai/issues/1977)) ([bf3b4ff](https://github.com/dryvist/ansible-proxmox-ai/commit/bf3b4ffb78c4b32bdd6a4109962afd476fe4a7ee))
* **pre-commit:** wait for the ansible-lint lock without busy-polling ([#1967](https://github.com/dryvist/ansible-proxmox-ai/issues/1967)) ([cd325b8](https://github.com/dryvist/ansible-proxmox-ai/commit/cd325b8f6cf533a8d32e51e8e3dd5e61f520cca1))
* **untrusted-classify:** retry a classify timeout once ([#1976](https://github.com/dryvist/ansible-proxmox-ai/issues/1976)) ([d1910c6](https://github.com/dryvist/ansible-proxmox-ai/commit/d1910c68fd4b6527e5e4ac42f690a013a1072944))

## [2.15.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.14.0...v2.15.0) (2026-11-03)


### Features

* **dify_docker:** read the production admin credentials from the OpenBao leaf ([#1924](https://github.com/dryvist/ansible-proxmox-ai/issues/1924)) ([cadde86](https://github.com/dryvist/ansible-proxmox-ai/commit/cadde86ee81d83ce2539188f53b5b53fb1fd6904))
* **hermes-relay:** fire every matching Dify route ([#1936](https://github.com/dryvist/ansible-proxmox-ai/issues/1936)) ([93a652d](https://github.com/dryvist/ansible-proxmox-ai/commit/93a652d9db2bc0c5c97bf24c6750939739cb83f7))
* **hermes-relay:** route matching events to Dify workflow runs ([#1930](https://github.com/dryvist/ansible-proxmox-ai/issues/1930)) ([31c6ba2](https://github.com/dryvist/ansible-proxmox-ai/commit/31c6ba2746b5fd6769a5621a5d7be90c2e8cfa8d))
* **hermes-relay:** route merged PRs to the doc-contradiction finder ([#1937](https://github.com/dryvist/ansible-proxmox-ai/issues/1937)) ([61c39b3](https://github.com/dryvist/ansible-proxmox-ai/commit/61c39b3641d7f05dcbca1b08f5c62b4c1267b19c))
* **llm_router:** register every OpenCode Go model ([#1950](https://github.com/dryvist/ansible-proxmox-ai/issues/1950)) ([f7cae14](https://github.com/dryvist/ansible-proxmox-ai/commit/f7cae142a7f9128849551fee4562e78a2ac92262))
* **llm-router:** prefer local medium for complex and reasoning tiers ([#1928](https://github.com/dryvist/ansible-proxmox-ai/issues/1928)) ([b602a00](https://github.com/dryvist/ansible-proxmox-ai/commit/b602a0098ac7e7704154ab8d55edab6534378cd9))


### Bug Fixes

* **hermes-relay:** send each Dify route the start variables its workflow requires ([#1938](https://github.com/dryvist/ansible-proxmox-ai/issues/1938)) ([85dc848](https://github.com/dryvist/ansible-proxmox-ai/commit/85dc848c2fa8e860035acbae4566f0579342532a))
* **llm_router:** disable the codex-api Hermes rung and align its pinned tests ([#1923](https://github.com/dryvist/ansible-proxmox-ai/issues/1923)) ([f05b187](https://github.com/dryvist/ansible-proxmox-ai/commit/f05b187396fe543534ccac8c919e5bfb94bd8e9c))
* **llm-gpu-serving:** request priority scheduling for the vLLM unit ([#1939](https://github.com/dryvist/ansible-proxmox-ai/issues/1939)) ([1b74fcb](https://github.com/dryvist/ansible-proxmox-ai/commit/1b74fcbe04035ffa7c36df0a8c6f9d21ef978a80))

## [2.14.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.13.1...v2.14.0) (2026-11-03)


### Features

* **llm-router:** stage gpt-oss-120b as a disabled large-tier entry ([#1931](https://github.com/dryvist/ansible-proxmox-ai/issues/1931)) ([910a5b8](https://github.com/dryvist/ansible-proxmox-ai/commit/910a5b846d0700681d664eae9449d3bc3dd92b1b))

## [2.13.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.13.0...v2.13.1) (2026-11-03)


### Bug Fixes

* **dify_docker:** define the model endpoint for the evaluation Dify group ([#1918](https://github.com/dryvist/ansible-proxmox-ai/issues/1918)) ([46c9c81](https://github.com/dryvist/ansible-proxmox-ai/commit/46c9c81326f95411fcb6bbfb564ad6df6f2f514d))
* **llm_model_campaign:** latency gate rejects negative and untyped samples ([#1919](https://github.com/dryvist/ansible-proxmox-ai/issues/1919)) ([dfee2ea](https://github.com/dryvist/ansible-proxmox-ai/commit/dfee2eaab4db8f85f97f29f7e907551a2812078b))

## [2.13.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.12.0...v2.13.0) (2026-11-02)


### Features

* **agentgateway:** enable the staged reader facade ([f2122e1](https://github.com/dryvist/ansible-proxmox-ai/commit/f2122e160e8301718f44df630531fbeb27f21a89))
* **campaign:** expand sample-slice cells ([#1895](https://github.com/dryvist/ansible-proxmox-ai/issues/1895)) ([997ac44](https://github.com/dryvist/ansible-proxmox-ai/commit/997ac44bc1aa3752aa273bf5599ebf1e151e4f7f))
* **dify_docker:** pin Dify 1.18.0 and add its agent runtime ([#1857](https://github.com/dryvist/ansible-proxmox-ai/issues/1857)) ([7bd7fb2](https://github.com/dryvist/ansible-proxmox-ai/commit/7bd7fb21511fe56688d8679573befe89d6e74457))
* give public roster agents a public-class router key ([#1870](https://github.com/dryvist/ansible-proxmox-ai/issues/1870)) ([25fcf31](https://github.com/dryvist/ansible-proxmox-ai/commit/25fcf31b5b93efd1c65161ca2f28dcb3d06550cf))
* **hermes_agent:** add a read-only cron delivery probe ([#1883](https://github.com/dryvist/ansible-proxmox-ai/issues/1883)) ([d84fcb2](https://github.com/dryvist/ansible-proxmox-ai/commit/d84fcb2b91b47863ec97fbaee78e62ca35740a9a))
* **hermes_agent:** add tagged converge entry points ([#1894](https://github.com/dryvist/ansible-proxmox-ai/issues/1894)) ([76e63ce](https://github.com/dryvist/ansible-proxmox-ai/commit/76e63ce6805bb036504371c188b42ce0873ebc6c))
* **hermes_agent:** re-land the local-only eval profile ([#1848](https://github.com/dryvist/ansible-proxmox-ai/issues/1848)) ([01dbfbb](https://github.com/dryvist/ansible-proxmox-ai/commit/01dbfbbb8b27ca0a19141a6b4538636afe5df673))
* **hermes_agent:** read profile channels from the run environment like the home channel ([#1867](https://github.com/dryvist/ansible-proxmox-ai/issues/1867)) ([d4a81c1](https://github.com/dryvist/ansible-proxmox-ai/commit/d4a81c1c1f037362c9c6ab7eb13f9692a3408b82))
* **hermes_agent:** render the eval profile's own API_SERVER_KEY ([#1887](https://github.com/dryvist/ansible-proxmox-ai/issues/1887)) ([f7e1def](https://github.com/dryvist/ansible-proxmox-ai/commit/f7e1defec7d755eb409568948b17f5b2c03b9246))
* **hermes_agent:** unblock named Kanban cards on converge ([#1861](https://github.com/dryvist/ansible-proxmox-ai/issues/1861)) ([6c59a4b](https://github.com/dryvist/ansible-proxmox-ai/commit/6c59a4b1b84b125fef9553cbab1cddb4c0bc7229))
* **inventory:** add medium vLLM campaign target ([#1892](https://github.com/dryvist/ansible-proxmox-ai/issues/1892)) ([74499e8](https://github.com/dryvist/ansible-proxmox-ai/commit/74499e82dcbf2efeee78c9899f574408647b2ab9))
* **inventory:** enable the system1-v1 Laya fine-tune on the classify guest ([#1880](https://github.com/dryvist/ansible-proxmox-ai/issues/1880)) ([96d7119](https://github.com/dryvist/ansible-proxmox-ai/commit/96d7119202ad66dfa132c5330202e2b321db6e42))
* **langfuse:** restart named compose services on request ([#1869](https://github.com/dryvist/ansible-proxmox-ai/issues/1869)) ([8113247](https://github.com/dryvist/ansible-proxmox-ai/commit/81132472c4f8fb618dfd953e9863cec582faf371))
* **laya_systemone:** add an opt-in fine-tune step from RustFS data ([#1850](https://github.com/dryvist/ansible-proxmox-ai/issues/1850)) ([322fc4c](https://github.com/dryvist/ansible-proxmox-ai/commit/322fc4cf7d52731f7b375a1e8d06c6c1c432d3b8))
* **laya_systemone:** run fine-tuning as a detached job with dispatch and collect ([#1889](https://github.com/dryvist/ansible-proxmox-ai/issues/1889)) ([c0ecb4d](https://github.com/dryvist/ansible-proxmox-ai/commit/c0ecb4d32b5eae3a306b6346fc26c596b7ebb070))
* **laya_systemone:** score models on a held-out CSV after deploy ([#1882](https://github.com/dryvist/ansible-proxmox-ai/issues/1882)) ([741c38e](https://github.com/dryvist/ansible-proxmox-ai/commit/741c38e192109e67838dd1ecf52e6d28e912e5e1))
* **llm_model_campaign:** allow targeting the live serving profile for an artifact ([#1911](https://github.com/dryvist/ansible-proxmox-ai/issues/1911)) ([0e930e8](https://github.com/dryvist/ansible-proxmox-ai/commit/0e930e86a64f5e1e9ce1442b2f044a99a58f4427))
* **llm_router:** add an agent lane, public-cheap and agent-key priority ([#1858](https://github.com/dryvist/ansible-proxmox-ai/issues/1858)) ([84d3216](https://github.com/dryvist/ansible-proxmox-ai/commit/84d321674e3cfd3f2ed8146fb56baa150dbdcb0d))
* **llm_router:** declare the local-only Dify evaluation router key ([#1907](https://github.com/dryvist/ansible-proxmox-ai/issues/1907)) ([1918f6b](https://github.com/dryvist/ansible-proxmox-ai/commit/1918f6b2adb50c67ef7411f9200a6f77e8878afd))
* **llm_router:** enable the native prompt_caching pre-call check ([#1871](https://github.com/dryvist/ansible-proxmox-ai/issues/1871)) ([25659b9](https://github.com/dryvist/ansible-proxmox-ai/commit/25659b9470d11cbb54cddec9d76660e5350e6832))
* **llm_router:** generate per-app, per-tier MCP servers and single-server agent keys ([#1866](https://github.com/dryvist/ansible-proxmox-ai/issues/1866)) ([b6304b5](https://github.com/dryvist/ansible-proxmox-ai/commit/b6304b5dbfda36afd06deb0e4b61ab405ac20e34))
* **llm-model-campaign:** gate runs on interactive p95 latency ([#1860](https://github.com/dryvist/ansible-proxmox-ai/issues/1860)) ([4e121a1](https://github.com/dryvist/ansible-proxmox-ai/commit/4e121a1f54955542696c35d596441805005255a9))
* **nvidia_gpu_guest:** export DCGM power-limit and throttle fields ([#1849](https://github.com/dryvist/ansible-proxmox-ai/issues/1849)) ([f78c504](https://github.com/dryvist/ansible-proxmox-ai/commit/f78c504a14853551517a10c18b689a3a2fb07f8a))
* **qdrant_docker:** snapshot storage before an image upgrade ([#1897](https://github.com/dryvist/ansible-proxmox-ai/issues/1897)) ([ab90d3c](https://github.com/dryvist/ansible-proxmox-ai/commit/ab90d3cf1a3b6f3b6defd826d42decc2a9df84b9))
* **specialist_eval:** read the evaluation Dify router key from OpenBao ([#1909](https://github.com/dryvist/ansible-proxmox-ai/issues/1909)) ([6446290](https://github.com/dryvist/ansible-proxmox-ai/commit/6446290b835751214619fdff59b574358b501e35))
* **vllm_serving:** enable priority scheduling on vLLM units ([#1852](https://github.com/dryvist/ansible-proxmox-ai/issues/1852)) ([d5790ec](https://github.com/dryvist/ansible-proxmox-ai/commit/d5790ec5a711a839c46ea7d4af6e8eacc0705f97))


### Bug Fixes

* **dify_docker:** limit the Agent SSRF proxy to Compose-network clients ([#1862](https://github.com/dryvist/ansible-proxmox-ai/issues/1862)) ([ba811e5](https://github.com/dryvist/ansible-proxmox-ai/commit/ba811e519b85f42adde2684b49d7db9dd94b56ac))
* **dify_docker:** seed evaluation secrets through OpenBao and assert before rendering ([#1863](https://github.com/dryvist/ansible-proxmox-ai/issues/1863)) ([e949e4a](https://github.com/dryvist/ansible-proxmox-ai/commit/e949e4ae6a771e3bbe82df31e0869fa36f4ab2cc))
* **docker_engine:** fold the Docker apt repository into one line ([#1908](https://github.com/dryvist/ansible-proxmox-ai/issues/1908)) ([f311730](https://github.com/dryvist/ansible-proxmox-ai/commit/f3117301543b47059404d2bc0c674cca85fd7a13))
* **fabric_watchdog:** pin a job's cadence only on a new completed run ([#1842](https://github.com/dryvist/ansible-proxmox-ai/issues/1842)) ([c862064](https://github.com/dryvist/ansible-proxmox-ai/commit/c86206409efd5b77a2af56073fbc8fd056b2c786))
* **hermes_agent:** default the agent log level to INFO ([#1884](https://github.com/dryvist/ansible-proxmox-ai/issues/1884)) ([9657ce9](https://github.com/dryvist/ansible-proxmox-ai/commit/9657ce9fe9fe959e3261810b729ad1931dadd4d7))
* **hermes_agent:** deliver profile crons through their gateway route ([#1896](https://github.com/dryvist/ansible-proxmox-ai/issues/1896)) ([284f73e](https://github.com/dryvist/ansible-proxmox-ai/commit/284f73e643f8a169241a0dd7ab04bdbb212dd74a))
* **hermes_agent:** drop the private author token set ([#1846](https://github.com/dryvist/ansible-proxmox-ai/issues/1846)) ([65ef29b](https://github.com/dryvist/ansible-proxmox-ai/commit/65ef29b363bf02bdef3b3f275edb70ab9265d016))
* **hermes_agent:** export Langfuse spans through the OTel collector ([#1898](https://github.com/dryvist/ansible-proxmox-ai/issues/1898)) ([c028738](https://github.com/dryvist/ansible-proxmox-ai/commit/c028738c6f36c8199de9c3b020fe60df460046cd))
* **hermes_agent:** file work-supply findings as Kanban cards only ([#1841](https://github.com/dryvist/ansible-proxmox-ai/issues/1841)) ([f14c4e5](https://github.com/dryvist/ansible-proxmox-ai/commit/f14c4e51c491a45fccafa46b01f7ec0dd5171e05))
* **hermes_agent:** forward the dashboard journal through the Hermes rsyslog route ([#1855](https://github.com/dryvist/ansible-proxmox-ai/issues/1855)) ([10267cd](https://github.com/dryvist/ansible-proxmox-ai/commit/10267cd7a9746f64e9248cf17d47706f0df1a3ec))
* **hermes_agent:** install the Slack extra by pinned package name ([#1851](https://github.com/dryvist/ansible-proxmox-ai/issues/1851)) ([b095b44](https://github.com/dryvist/ansible-proxmox-ai/commit/b095b449d7ff54988d371f25f5bcf1540bb1ee6d))
* **hermes_agent:** keep the Slack credential in the default store only ([#1859](https://github.com/dryvist/ansible-proxmox-ai/issues/1859)) ([9d4ad62](https://github.com/dryvist/ansible-proxmox-ai/commit/9d4ad6288638e0adf84b67f83135e956a525c592))
* **hermes_agent:** pin root-home CLI calls and migrate satellite stray crons ([#1886](https://github.com/dryvist/ansible-proxmox-ai/issues/1886)) ([69cba35](https://github.com/dryvist/ansible-proxmox-ai/commit/69cba350d34942f59c88f5b207de23c7ab059696))
* **hermes_agent:** reconcile profile config backup directories ([#1875](https://github.com/dryvist/ansible-proxmox-ai/issues/1875)) ([01e5d29](https://github.com/dryvist/ansible-proxmox-ai/commit/01e5d293f931be2a6530319ebbc5be27bdd7ae83))
* **hermes_agent:** remove per-profile cron tick triggers ([#1877](https://github.com/dryvist/ansible-proxmox-ai/issues/1877)) ([63cbf51](https://github.com/dryvist/ansible-proxmox-ai/commit/63cbf51f8f2940b83e7a29470fd6cb73b01eaa99))
* **hermes_agent:** remove the codex_runner escalation path ([#1843](https://github.com/dryvist/ansible-proxmox-ai/issues/1843)) ([ca62f6c](https://github.com/dryvist/ansible-proxmox-ai/commit/ca62f6cb58e503eccddd9c1b2ad36f138fa1fe95))
* **hermes_agent:** route named-profile Slack crons and re-enable bounded zammad-review ([#1864](https://github.com/dryvist/ansible-proxmox-ai/issues/1864)) ([29c9cd3](https://github.com/dryvist/ansible-proxmox-ai/commit/29c9cd3fec58293e1b3a81ce95b99af5209f2c31))
* **hermes_agent:** show the dashboard response and journal on gate failure ([#1854](https://github.com/dryvist/ansible-proxmox-ai/issues/1854)) ([119f842](https://github.com/dryvist/ansible-proxmox-ai/commit/119f8425c6d3f2ebe2c4fe95687a9962570c6d7c))
* **hermes_agent:** treat no remaining codex-runner process as done ([#1912](https://github.com/dryvist/ansible-proxmox-ai/issues/1912)) ([0ce4271](https://github.com/dryvist/ansible-proxmox-ai/commit/0ce4271837f4a73920d210950a7629f8200607b8))
* **hermes_ui_docker:** clone mission-control without depth so reruns stay idempotent ([#1913](https://github.com/dryvist/ansible-proxmox-ai/issues/1913)) ([63977ff](https://github.com/dryvist/ansible-proxmox-ai/commit/63977ff506b57fa4578dd564b8c477a3f3a9d448))
* **hermes:** align cron targets with profile routes ([284f73e](https://github.com/dryvist/ansible-proxmox-ai/commit/284f73e643f8a169241a0dd7ab04bdbb212dd74a))
* **inventory:** skip roster agents without a container in the container-to-agent map ([#1872](https://github.com/dryvist/ansible-proxmox-ai/issues/1872)) ([c1799ae](https://github.com/dryvist/ansible-proxmox-ai/commit/c1799ae75929fc5991ab7f841b832c7907aa6a74))
* **laya_systemone:** free a shared GPU peer during fine-tuning ([#1885](https://github.com/dryvist/ansible-proxmox-ai/issues/1885)) ([1965019](https://github.com/dryvist/ansible-proxmox-ai/commit/1965019eadf261726c1be6e84cd33150dd0f75aa))
* **laya_systemone:** run the held-out evaluation as its own component ([#1904](https://github.com/dryvist/ansible-proxmox-ai/issues/1904)) ([eb79cf7](https://github.com/dryvist/ansible-proxmox-ai/commit/eb79cf7be8bf4c92be1986a3196f694a59acd627))
* **laya_systemone:** verify cached datasets, key reuse on all inputs, keep the old model until promotion ([#1853](https://github.com/dryvist/ansible-proxmox-ai/issues/1853)) ([a48793c](https://github.com/dryvist/ansible-proxmox-ai/commit/a48793c832445d6e08849ff116ee4ec72c989262))
* **llamaindex:** retry the Splunk export for several minutes ([#1845](https://github.com/dryvist/ansible-proxmox-ai/issues/1845)) ([7b26082](https://github.com/dryvist/ansible-proxmox-ai/commit/7b26082f20417ecbd090f396500b4e0e8b1c4ed4))
* **llm_model_campaign:** check lm-eval options on the command it runs ([#1905](https://github.com/dryvist/ansible-proxmox-ai/issues/1905)) ([a99bca2](https://github.com/dryvist/ansible-proxmox-ai/commit/a99bca2aa46a8fba9470f4883ed1d5acb8c86cf6))
* **llm_model_campaign:** latency gate reports its condition and scopes to GPU-served traffic ([#1916](https://github.com/dryvist/ansible-proxmox-ai/issues/1916)) ([44b99ce](https://github.com/dryvist/ansible-proxmox-ai/commit/44b99ceab738aa7314c27c4e50162feb31064f99))
* **llm_model_campaign:** read the KV capacity from the serving unit's current run ([#1906](https://github.com/dryvist/ansible-proxmox-ai/issues/1906)) ([5b8ac86](https://github.com/dryvist/ansible-proxmox-ai/commit/5b8ac86be3e12d985647a4ba4407e6e8bf9f0496))
* **llm_router:** exempt local-only Hermes keys and keep key values out of assert output ([#1868](https://github.com/dryvist/ansible-proxmox-ai/issues/1868)) ([232d47c](https://github.com/dryvist/ansible-proxmox-ai/commit/232d47cd2d3b5bbc080f2c33c90149a6a5f14cea))
* **llm_router:** remove hosted Z.ai GLM routes ([#1847](https://github.com/dryvist/ansible-proxmox-ai/issues/1847)) ([f02c53f](https://github.com/dryvist/ansible-proxmox-ai/commit/f02c53f6907bbfd48fe645a37e94b587c95b38cf))
* **llm_router:** resolve roster router keys only on router hosts ([#1879](https://github.com/dryvist/ansible-proxmox-ai/issues/1879)) ([7e6d072](https://github.com/dryvist/ansible-proxmox-ai/commit/7e6d07247e33b7acf4c3e000cbd05fe0d81a2327))
* **llm_router:** revert database rows on estate backends nothing renders ([#1881](https://github.com/dryvist/ansible-proxmox-ai/issues/1881)) ([97f5cfa](https://github.com/dryvist/ansible-proxmox-ai/commit/97f5cfac163a4bf32c0bc240beaa23ff9996ade2))
* **llm-model-campaign:** install lm-eval on vLLM targets ([#1902](https://github.com/dryvist/ansible-proxmox-ai/issues/1902)) ([d646952](https://github.com/dryvist/ansible-proxmox-ai/commit/d646952d8ef27b313ef1e16063a3984d915b8289))
* **llm-router:** route sandbox OpenCode by model id ([#1901](https://github.com/dryvist/ansible-proxmox-ai/issues/1901)) ([a27fd22](https://github.com/dryvist/ansible-proxmox-ai/commit/a27fd225c28263f7a8ac70e9b8ade57189a1b6dd))
* **model-campaign:** cap each cell at nine minutes ([#1891](https://github.com/dryvist/ansible-proxmox-ai/issues/1891)) ([99f9474](https://github.com/dryvist/ansible-proxmox-ai/commit/99f947438765a224d83ea20483cb222edd1d614e))
* **openbao_secrets:** fetch roster domains only for the plays that read them ([#1878](https://github.com/dryvist/ansible-proxmox-ai/issues/1878)) ([5e72ee9](https://github.com/dryvist/ansible-proxmox-ai/commit/5e72ee9e2c9771558ad19ca516594b3a2f95548d))
* **openbao_secrets:** read ai/&lt;agent&gt; only for guest-backed roster agents ([#1874](https://github.com/dryvist/ansible-proxmox-ai/issues/1874)) ([305049d](https://github.com/dryvist/ansible-proxmox-ai/commit/305049dad4054ada44fa261baa49779cf8a7c187))
* **openbao_secrets:** skip the own domain of a container-less roster agent that owns nothing ([#1914](https://github.com/dryvist/ansible-proxmox-ai/issues/1914)) ([f460797](https://github.com/dryvist/ansible-proxmox-ai/commit/f460797f7ef30760c5786db9b1f0b066be318228))
* **qdrant_docker:** verify the pre-upgrade snapshot and check free space first ([#1903](https://github.com/dryvist/ansible-proxmox-ai/issues/1903)) ([4eba93a](https://github.com/dryvist/ansible-proxmox-ai/commit/4eba93ac08b173346946359b807d83a4ce504c0e))

## [2.12.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.11.1...v2.12.0) (2026-11-01)


### Features

* **agentgateway_docker:** add the caller facade canary route and fail-closed owner checks ([#1830](https://github.com/dryvist/ansible-proxmox-ai/issues/1830)) ([c815d68](https://github.com/dryvist/ansible-proxmox-ai/commit/c815d680169fb17d121d4fb4534acf20c8dc96dd))
* **hermes_agent:** add an isolated eval profile with a local-only router key ([#1833](https://github.com/dryvist/ansible-proxmox-ai/issues/1833)) ([33cd5f2](https://github.com/dryvist/ansible-proxmox-ai/commit/33cd5f274bc74bafc79af47979d5a94a713b9280))
* **nvidia_gpu_guest:** set GPU power limit per host ([#1818](https://github.com/dryvist/ansible-proxmox-ai/issues/1818)) ([8fcbe74](https://github.com/dryvist/ansible-proxmox-ai/commit/8fcbe749c055851af8d2fbb0c290feabafe50c45))
* **roles:** make the Dify and Langflow OpenBao secret paths overridable per instance ([#1826](https://github.com/dryvist/ansible-proxmox-ai/issues/1826)) ([b213955](https://github.com/dryvist/ansible-proxmox-ai/commit/b21395553f44a578b55b967ded811b07499e48c4))
* **sim_docker:** add Sim evaluation role and opt-in specialist-eval playbook ([#1827](https://github.com/dryvist/ansible-proxmox-ai/issues/1827)) ([c2be360](https://github.com/dryvist/ansible-proxmox-ai/commit/c2be3601ec20caa031164b1c03ba0e5fb1e1eb04))
* **specialist-eval:** add Dify and Langflow evaluation groups with secret isolation ([#1829](https://github.com/dryvist/ansible-proxmox-ai/issues/1829)) ([ffaeffe](https://github.com/dryvist/ansible-proxmox-ai/commit/ffaeffee71a6184147cd7bde87eadc524c3d97ff))


### Bug Fixes

* **dify_docker:** apply pending database migrations after deploy ([#1821](https://github.com/dryvist/ansible-proxmox-ai/issues/1821)) ([e4810d4](https://github.com/dryvist/ansible-proxmox-ai/commit/e4810d45ad9f50ea656fb600d0157f2e119faacf))
* **dify_docker:** open the console session in check mode ([#1817](https://github.com/dryvist/ansible-proxmox-ai/issues/1817)) ([1940034](https://github.com/dryvist/ansible-proxmox-ai/commit/19400344894b17bb68ca6710fc93fdb5b81827c6))
* **dify_docker:** send the console login password Base64-encoded ([#1825](https://github.com/dryvist/ansible-proxmox-ai/issues/1825)) ([8be5741](https://github.com/dryvist/ansible-proxmox-ai/commit/8be5741215431e0ec6453614e96bc8b8484a35fe))
* **dify_docker:** send web server-side API calls to the internal api service ([#1822](https://github.com/dryvist/ansible-proxmox-ai/issues/1822)) ([8dc80b4](https://github.com/dryvist/ansible-proxmox-ai/commit/8dc80b41db19d976b60c2945e6ccdd67ea94e745))
* **hermes_agent:** bracket the kanban digest truncation marker ([#1838](https://github.com/dryvist/ansible-proxmox-ai/issues/1838)) ([0597118](https://github.com/dryvist/ansible-proxmox-ai/commit/059711844138518a56dd66b4df11bd972a388079))
* **langflow:** pin the app image by digest ([#1832](https://github.com/dryvist/ansible-proxmox-ai/issues/1832)) ([758e6a1](https://github.com/dryvist/ansible-proxmox-ai/commit/758e6a13a2e793c08534b003a5f6219efbf19105))
* **langfuse:** provision project keys through the guest's web port ([#1824](https://github.com/dryvist/ansible-proxmox-ai/issues/1824)) ([e146233](https://github.com/dryvist/ansible-proxmox-ai/commit/e146233129aa8ab50feb962b8f9e55820f9a12cb))
* **langfuse:** write project keys with the converge writer token ([#1813](https://github.com/dryvist/ansible-proxmox-ai/issues/1813)) ([d3c8617](https://github.com/dryvist/ansible-proxmox-ai/commit/d3c86179ad19d502b2ff805a421d5977f27808fe))
* **llm_router:** exclude Hermes agent deployments from background health checks ([#1819](https://github.com/dryvist/ansible-proxmox-ai/issues/1819)) ([57facd3](https://github.com/dryvist/ansible-proxmox-ai/commit/57facd38a28797b469f03e407867aec705ebbc24))
* **llm_router:** raise the Hindsight key rpm limit to 120 ([#1815](https://github.com/dryvist/ansible-proxmox-ai/issues/1815)) ([5bf5beb](https://github.com/dryvist/ansible-proxmox-ai/commit/5bf5beb350c9f574f1dda0b96463746afbb5bf96))
* **llm-serving:** apply GPU power limit on every NVIDIA guest ([#1820](https://github.com/dryvist/ansible-proxmox-ai/issues/1820)) ([ace918b](https://github.com/dryvist/ansible-proxmox-ai/commit/ace918b7755de8d85bc77e6304b390a090c255eb))
* **openbao_secrets:** accept the converge writer token up to the AppRole ceiling ([#1828](https://github.com/dryvist/ansible-proxmox-ai/issues/1828)) ([7077bde](https://github.com/dryvist/ansible-proxmox-ai/commit/7077bde848e16f7ac3eb2dad23ccafaa15b67513))
* **openbao_secrets:** seed with the runner short-lived writer token ([#1809](https://github.com/dryvist/ansible-proxmox-ai/issues/1809)) ([7d231f5](https://github.com/dryvist/ansible-proxmox-ai/commit/7d231f544483637f272e5406ec12cf60fa9ad9f0))
* **sim:** bind seed writer policy and cover wiring ([6e731a9](https://github.com/dryvist/ansible-proxmox-ai/commit/6e731a9566c5acb69ec6b3275abe516bf9e00f0a))
* **tests:** use a non-registry model name in the llamaindex index test ([#1814](https://github.com/dryvist/ansible-proxmox-ai/issues/1814)) ([415a7b3](https://github.com/dryvist/ansible-proxmox-ai/commit/415a7b3b396a5ff5b947024f7e2152c1b2c4f036))

## [2.11.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.11.0...v2.11.1) (2026-10-31)


### Bug Fixes

* **agentgateway:** install httpx for the FastMCP sidecars ([#1811](https://github.com/dryvist/ansible-proxmox-ai/issues/1811)) ([3c14224](https://github.com/dryvist/ansible-proxmox-ai/commit/3c14224ee8fd2f363f141c1b35614657416c4f6d))
* **llamaindex:** retry transient export and embed errors and log the reason ([#1810](https://github.com/dryvist/ansible-proxmox-ai/issues/1810)) ([f8bf295](https://github.com/dryvist/ansible-proxmox-ai/commit/f8bf295c1567cbfd7c69f5da518bf84cd97962af))

## [2.11.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.10.0...v2.11.0) (2026-10-30)


### Features

* **hindsight:** upgrade to 1.1 with explicit service controls ([a376a53](https://github.com/dryvist/ansible-proxmox-ai/commit/a376a534358ab5a1d77a4c9d9710de640a5fa09b))


### Bug Fixes

* **dify_docker:** bind-mount sandbox /var/sandbox ([#1802](https://github.com/dryvist/ansible-proxmox-ai/issues/1802)) ([ef285e5](https://github.com/dryvist/ansible-proxmox-ai/commit/ef285e50c858c219dbe7b28b899c0ed65f88456c))
* **fabric_watchdog:** keep the ceiling at or above a job's own cadence ([#1805](https://github.com/dryvist/ansible-proxmox-ai/issues/1805)) ([3ff16a5](https://github.com/dryvist/ansible-proxmox-ai/commit/3ff16a5eecc361e7a682c89430af9b56d231036d))
* **gpu-serving:** expose nvidia_gpu_guest defaults to engine roles ([#1804](https://github.com/dryvist/ansible-proxmox-ai/issues/1804)) ([b13c317](https://github.com/dryvist/ansible-proxmox-ai/commit/b13c3175e20a7e66e23dd23da95896dc82459196))

## [2.10.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.9.0...v2.10.0) (2026-10-30)


### Features

* **hermes_agent:** presence-gated Home Assistant plugin for homelab-admin ([#1761](https://github.com/dryvist/ansible-proxmox-ai/issues/1761)) ([5216d03](https://github.com/dryvist/ansible-proxmox-ai/commit/5216d031ea178eaef8190a19ba9bc3bb2b2a921c))
* **hermes_agent:** wire the Home Assistant URL and token read for Hermes ([#1799](https://github.com/dryvist/ansible-proxmox-ai/issues/1799)) ([f9ee94e](https://github.com/dryvist/ansible-proxmox-ai/commit/f9ee94e16eda5f248dbeb2cd4829a3f9c1a2e4d7))
* **langfuse:** provision Hermes agent project keys behind a never tag ([#1794](https://github.com/dryvist/ansible-proxmox-ai/issues/1794)) ([a33bf79](https://github.com/dryvist/ansible-proxmox-ai/commit/a33bf79c95697ff2a29b8162b3b956ee2bd8742d))
* **llm_router:** grant the workstation key the classifier pass-through ([#1796](https://github.com/dryvist/ansible-proxmox-ai/issues/1796)) ([6e22899](https://github.com/dryvist/ansible-proxmox-ai/commit/6e228993456f3872df76b9d02613347a9f8be64b))
* **llm_router:** pass /v1/systemone through to the classifier ([#1777](https://github.com/dryvist/ansible-proxmox-ai/issues/1777)) ([09c2e64](https://github.com/dryvist/ansible-proxmox-ai/commit/09c2e64fadcc540f76ba24391eca7a9d01848a2f))


### Bug Fixes

* align controller provisioning and fixture checks ([#1798](https://github.com/dryvist/ansible-proxmox-ai/issues/1798)) ([6ae2d8e](https://github.com/dryvist/ansible-proxmox-ai/commit/6ae2d8e9178a0e2f177e57ca9ce81990fbb67b3e))
* **ci:** remove data-contract step for deleted login test ([#1776](https://github.com/dryvist/ansible-proxmox-ai/issues/1776)) ([eef1ec6](https://github.com/dryvist/ansible-proxmox-ai/commit/eef1ec618b4016836598d8179573dd0fb6e49134))
* enforce request attribution and shared seed contracts ([45f03c7](https://github.com/dryvist/ansible-proxmox-ai/commit/45f03c72d97ff19fe66b3b23fa207974bf03be69))
* **hermes_agent:** list cron jobs only in job homes that exist ([#1774](https://github.com/dryvist/ansible-proxmox-ai/issues/1774)) ([eb207e0](https://github.com/dryvist/ansible-proxmox-ai/commit/eb207e0e2d3766bd5048aa28835bf1dbda85db35))
* **hermes_agent:** mark the backup-outcome day checked before querying ([#1795](https://github.com/dryvist/ansible-proxmox-ai/issues/1795)) ([fe64ed4](https://github.com/dryvist/ansible-proxmox-ai/commit/fe64ed4f7be9705a62968f3ea90a5fc1063dfdcd))
* **hermes_agent:** match the gateway gate on the gateway subcommand ([#1782](https://github.com/dryvist/ansible-proxmox-ai/issues/1782)) ([36dbc09](https://github.com/dryvist/ansible-proxmox-ai/commit/36dbc09a7859edde134a082f04e57b55add10e1b))
* **hermes_agent:** pass the service user to the Hermes install ([#1767](https://github.com/dryvist/ansible-proxmox-ai/issues/1767)) ([8972cd0](https://github.com/dryvist/ansible-proxmox-ai/commit/8972cd0b0db65a910f25232e1e010f33ff27e641))
* **hermes_agent:** read each Slack agent's bot token from its platform env field ([#1785](https://github.com/dryvist/ansible-proxmox-ai/issues/1785)) ([f3019dd](https://github.com/dryvist/ansible-proxmox-ai/commit/f3019dd03475661a2970db33681e6c650ac1ccc4))
* **hermes_agent:** use the PM-selected Hermes virtualenv ([#1766](https://github.com/dryvist/ansible-proxmox-ai/issues/1766)) ([1bb9cd9](https://github.com/dryvist/ansible-proxmox-ai/commit/1bb9cd900b4231f95dce5be541aa1b927f22c112))
* **hermes_agent:** verify readback asserts and re-anchor them to v0.22.5 ([#1762](https://github.com/dryvist/ansible-proxmox-ai/issues/1762)) ([630f035](https://github.com/dryvist/ansible-proxmox-ai/commit/630f035c6f94cb0c1b26833307269f0ecb873db8))
* **hermes_agent:** wait for the api_server listener after a gateway restart ([#1784](https://github.com/dryvist/ansible-proxmox-ai/issues/1784)) ([9f16e17](https://github.com/dryvist/ansible-proxmox-ai/commit/9f16e173a39b2301733cee7a30f84ef6129cebb3))
* **llamaindex:** run the agent-session export before the index rebuild ([#1797](https://github.com/dryvist/ansible-proxmox-ai/issues/1797)) ([6c6b6f3](https://github.com/dryvist/ansible-proxmox-ai/commit/6c6b6f3953a7c51b8f5f77ed48b6a9e3f78ce7ef))
* **llm_router:** assert the classifier bearer with the shared guard ([#1788](https://github.com/dryvist/ansible-proxmox-ai/issues/1788)) ([ba78268](https://github.com/dryvist/ansible-proxmox-ai/commit/ba78268f6e4586b497282e8d062fcd8bf23b8e09))
* **llm_router:** classify the classifier pass-through's state text ([#1800](https://github.com/dryvist/ansible-proxmox-ai/issues/1800)) ([49338e8](https://github.com/dryvist/ansible-proxmox-ai/commit/49338e8ff4e54b24845ea9de74c5f80f6395c170))
* **llm_router:** fall back to the controller env for the classifier bearer ([#1789](https://github.com/dryvist/ansible-proxmox-ai/issues/1789)) ([d8d8642](https://github.com/dryvist/ansible-proxmox-ai/commit/d8d8642f99f720f3381b51c70c3ed9ca6e50fa8d))
* **llm_router:** resolve GPU member ports from a tofu constant key ([#1791](https://github.com/dryvist/ansible-proxmox-ai/issues/1791)) ([6a10a29](https://github.com/dryvist/ansible-proxmox-ai/commit/6a10a29f3086e727b2d28ca7bb6a9de89eb20f07))
* **llm_router:** resolve the classifier target as a role default ([#1792](https://github.com/dryvist/ansible-proxmox-ai/issues/1792)) ([4adcb56](https://github.com/dryvist/ansible-proxmox-ai/commit/4adcb560bc25012daa4a037cd4f9f24e9e61b5e3))
* **schedules:** move scheduled jobs off the grid ([#1773](https://github.com/dryvist/ansible-proxmox-ai/issues/1773)) ([293ce0d](https://github.com/dryvist/ansible-proxmox-ai/commit/293ce0d78a8f9fb5de93acb3aac1b2ed8304b0d2))

## [2.9.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.8.0...v2.9.0) (2026-10-28)


### Features

* **agentgateway:** validate per-caller keys on the memory, docs, Vikunja and Nautobot MCP routes ([#1736](https://github.com/dryvist/ansible-proxmox-ai/issues/1736)) ([d7da173](https://github.com/dryvist/ansible-proxmox-ai/commit/d7da173653436678350c1f150f959c9ddc992bcc))
* **hermes_agent:** upgrade Hermes to v0.22.5 with pinned memory and tracing plugins ([#1759](https://github.com/dryvist/ansible-proxmox-ai/issues/1759)) ([9f603cf](https://github.com/dryvist/ansible-proxmox-ai/commit/9f603cf88c648a5819addd762ed6334271897584))
* **hermes:** serve Hermes over A2A through agentgateway for trusted callers ([#1739](https://github.com/dryvist/ansible-proxmox-ai/issues/1739)) ([2054d63](https://github.com/dryvist/ansible-proxmox-ai/commit/2054d63bc7ce5fc9af405c1864995105cdbb259d))
* **hermes:** UTC window timers and a daily backup-alert check ([#1755](https://github.com/dryvist/ansible-proxmox-ai/issues/1755)) ([252f0c7](https://github.com/dryvist/ansible-proxmox-ai/commit/252f0c76d846b72d476f77f684609b94c9f80a2f))
* **langfuse:** curate Stage 0 traces into deterministic train and holdout datasets ([#1738](https://github.com/dryvist/ansible-proxmox-ai/issues/1738)) ([12355d3](https://github.com/dryvist/ansible-proxmox-ai/commit/12355d37530281f29ad85f23e54373b8ddb45f24))
* **llm_router:** clamp each caller's router key grants to its trust tier ceiling ([#1740](https://github.com/dryvist/ansible-proxmox-ai/issues/1740)) ([8b3522a](https://github.com/dryvist/ansible-proxmox-ai/commit/8b3522ada3d4102cf21894f99cfb1dceb7c3c8b7))
* **llm-router:** classify untrusted-tier requests and refuse unless public ([#1746](https://github.com/dryvist/ansible-proxmox-ai/issues/1746)) ([6a135c7](https://github.com/dryvist/ansible-proxmox-ai/commit/6a135c71d05ebc497e960bb078d7785321be9392))
* **llm-router:** derive one GPU deployment per llm_gpu_group member ([#1750](https://github.com/dryvist/ansible-proxmox-ai/issues/1750)) ([b34e72d](https://github.com/dryvist/ansible-proxmox-ai/commit/b34e72db904d5d076e9493256b6e7586989852d4))
* **trials:** run baseline and candidate campaign passes under one trial lock and write a verdict ([#1742](https://github.com/dryvist/ansible-proxmox-ai/issues/1742)) ([8e74ce3](https://github.com/dryvist/ansible-proxmox-ai/commit/8e74ce3237cee12567d7ce999d9250d5f4cf1f12))


### Bug Fixes

* **agentgateway:** never render empty caller keys ([#1744](https://github.com/dryvist/ansible-proxmox-ai/issues/1744)) ([7439966](https://github.com/dryvist/ansible-proxmox-ai/commit/74399661b4b9737c352cea448e73339b1490e97d))
* **agentgateway:** never render empty caller keys; require the key reader domain ([7439966](https://github.com/dryvist/ansible-proxmox-ai/commit/74399661b4b9737c352cea448e73339b1490e97d))
* **agentgateway:** strip the Hermes A2A route prefix before proxying ([#1745](https://github.com/dryvist/ansible-proxmox-ai/issues/1745)) ([f62613d](https://github.com/dryvist/ansible-proxmox-ai/commit/f62613d32abead26ec7b6c116439fc7a1abda628))
* **clickhouse_docker:** read the ingest password from its own path and re-apply user passwords ([#1733](https://github.com/dryvist/ansible-proxmox-ai/issues/1733)) ([1eeacb7](https://github.com/dryvist/ansible-proxmox-ai/commit/1eeacb7837aee56d80c2221fbe555c99ec0667e5))
* **hermes_agent:** enable the bundled Langfuse tracing plugin ([#1756](https://github.com/dryvist/ansible-proxmox-ai/issues/1756)) ([dfdb3af](https://github.com/dryvist/ansible-proxmox-ai/commit/dfdb3af8b443c64a1b19bbc962406bdc2f3bb571))
* **hermes_agent:** install drain wrapper before first restart notify ([#1751](https://github.com/dryvist/ansible-proxmox-ai/issues/1751)) ([6b15cd9](https://github.com/dryvist/ansible-proxmox-ai/commit/6b15cd93ad2013cb9ce809bd146210f6e9c07a04))
* **hermes_agent:** raise on unset PROXMOX_SUBDOMAIN for the Langfuse URL ([#1757](https://github.com/dryvist/ansible-proxmox-ai/issues/1757)) ([18efa68](https://github.com/dryvist/ansible-proxmox-ai/commit/18efa68e621b85cd10071b18683a3c49f173ddba))
* **hindsight:** back up with the deployed image and restart drained replicas on failure ([#1749](https://github.com/dryvist/ansible-proxmox-ai/issues/1749)) ([31597d1](https://github.com/dryvist/ansible-proxmox-ai/commit/31597d1b37bb9a5b73e4d849fc48e56e67d4f512))
* **hindsight:** run retain on the medium capability with four in flight ([#1748](https://github.com/dryvist/ansible-proxmox-ai/issues/1748)) ([84f855b](https://github.com/dryvist/ansible-proxmox-ai/commit/84f855b48cf35539e9b76a7c86620999f8b1ef08))
* **inventory:** read the Ada serving port from the controller tofu_data ([#1754](https://github.com/dryvist/ansible-proxmox-ai/issues/1754)) ([29473bd](https://github.com/dryvist/ansible-proxmox-ai/commit/29473bd77a26ab19e718a17334d3338470e1e12f))
* **inventory:** read the Ada serving port from the controller's tofu_data ([29473bd](https://github.com/dryvist/ansible-proxmox-ai/commit/29473bd77a26ab19e718a17334d3338470e1e12f))
* **llm_router:** turn thinking off on the small route group ([#1753](https://github.com/dryvist/ansible-proxmox-ai/issues/1753)) ([ac5d3ad](https://github.com/dryvist/ansible-proxmox-ai/commit/ac5d3adb666c9623b114b2635d219759ac406aab))
* **llm-router:** reconcile the trust_tier marker onto live caller keys ([#1747](https://github.com/dryvist/ansible-proxmox-ai/issues/1747)) ([ec079f9](https://github.com/dryvist/ansible-proxmox-ai/commit/ec079f9a90698b80e7147323747a6e698383e8b9))
* **verify:** assert lane headers as returned and prove failover on request ([#1737](https://github.com/dryvist/ansible-proxmox-ai/issues/1737)) ([d5aec99](https://github.com/dryvist/ansible-proxmox-ai/commit/d5aec997de0990f77313a9d53e1f68c0d4ef053b))

## [2.8.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.7.0...v2.8.0) (2026-10-25)


### Features

* **llm_router:** tag responses with their lane and add a lane-walk probe ([#1731](https://github.com/dryvist/ansible-proxmox-ai/issues/1731)) ([292fcbf](https://github.com/dryvist/ansible-proxmox-ai/commit/292fcbfa4049c88f4f47c2365d3abbd6826c2c3c))

## [2.7.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.6.0...v2.7.0) (2026-10-25)


### Features

* add optional agent session semantic index ([#1671](https://github.com/dryvist/ansible-proxmox-ai/issues/1671)) ([88ff797](https://github.com/dryvist/ansible-proxmox-ai/commit/88ff797b5fdc4ca9865d50bd776f273c6ae12b68))
* **agentgateway-docker:** add the Hindsight bank ACL route ([#1694](https://github.com/dryvist/ansible-proxmox-ai/issues/1694)) ([f4deb12](https://github.com/dryvist/ansible-proxmox-ai/commit/f4deb1278272ce06f9fa4ac82111111b84882160))
* **agentgateway:** accept a bearer agent key on the Hindsight route ([#1709](https://github.com/dryvist/ansible-proxmox-ai/issues/1709)) ([e0fd114](https://github.com/dryvist/ansible-proxmox-ai/commit/e0fd11423e5a7269dfe6df4a5bb4181ed8a2ad93))
* **agentgateway:** give each roster agent a Hindsight bank per trust tier ([#1708](https://github.com/dryvist/ansible-proxmox-ai/issues/1708)) ([054d210](https://github.com/dryvist/ansible-proxmox-ai/commit/054d21069bcd3160a74fad9acf87b3c752694927))
* **agentgateway:** issue gateway keys and tier banks to registry callers ([#1712](https://github.com/dryvist/ansible-proxmox-ai/issues/1712)) ([39a0548](https://github.com/dryvist/ansible-proxmox-ai/commit/39a054886cb2f225d8574a82dca1cb501c3c5ec8))
* **agentgateway:** upgrade to v1.6.0 ([#1683](https://github.com/dryvist/ansible-proxmox-ai/issues/1683)) ([1861e97](https://github.com/dryvist/ansible-proxmox-ai/commit/1861e97457cc3ef3796397b724a34700fdb2004f))
* **clickhouse-docker:** add llm conversation schema and cribl ingest user ([#1703](https://github.com/dryvist/ansible-proxmox-ai/issues/1703)) ([28a9179](https://github.com/dryvist/ansible-proxmox-ai/commit/28a9179faa07fe04d931f6a36676c823c70abe8f))
* enable the agent session index ([#1697](https://github.com/dryvist/ansible-proxmox-ai/issues/1697)) ([ae0e31a](https://github.com/dryvist/ansible-proxmox-ai/commit/ae0e31a2a13b9fce9066c78dbbfd90c90a238a21))
* **hermes_agent:** use the gateway Hindsight route once the caller key is seeded ([#1714](https://github.com/dryvist/ansible-proxmox-ai/issues/1714)) ([6057684](https://github.com/dryvist/ansible-proxmox-ai/commit/60576841add7059ede093d238362eb3490ed8d25))
* **hindsight-docker:** upgrade the Hindsight server to 0.10.3 ([#1692](https://github.com/dryvist/ansible-proxmox-ai/issues/1692)) ([ef83f4a](https://github.com/dryvist/ansible-proxmox-ai/commit/ef83f4afc1e5c0dbef0f16cbee701b8a07cf4d0c))
* **llm_router:** exclude hosted route classes for zcode and sandbox-agent ([#1720](https://github.com/dryvist/ansible-proxmox-ai/issues/1720)) ([e74dac8](https://github.com/dryvist/ansible-proxmox-ai/commit/e74dac83b93777e42f84a46b348a08e53f424077))
* **llm_router:** publish every served router name in the alias contract ([#1725](https://github.com/dryvist/ansible-proxmox-ai/issues/1725)) ([33a1585](https://github.com/dryvist/ansible-proxmox-ai/commit/33a158571a5efdeb5ce854acfe444b7d7f3b5e67))
* **llm_router:** serve the lane aliases and check the lane vocabulary ([#1679](https://github.com/dryvist/ansible-proxmox-ai/issues/1679)) ([d79305c](https://github.com/dryvist/ansible-proxmox-ai/commit/d79305c117f8898bc2e54b869ea7948a133f12f3))
* **llm-router:** add lane fallback chains for light, standard and critical ([#1691](https://github.com/dryvist/ansible-proxmox-ai/issues/1691)) ([6b18f60](https://github.com/dryvist/ansible-proxmox-ai/commit/6b18f60a9b2cd5d7f9f4e98623997aaa547f96d6))
* **llm-router:** check lane alias names against the shared contract ([#1718](https://github.com/dryvist/ansible-proxmox-ai/issues/1718)) ([ee352b9](https://github.com/dryvist/ansible-proxmox-ai/commit/ee352b9f8037893c70fe3daa62be4f06fdd121ab))
* **nvidia-gpu-guest:** install the DCGM exporter on Debian 13 guests ([#1689](https://github.com/dryvist/ansible-proxmox-ai/issues/1689)) ([a60d138](https://github.com/dryvist/ansible-proxmox-ai/commit/a60d138a931e9fe20c5a2210cd74de2f375a211c))
* **otel:** send OTLP telemetry through the otel front door ([#1704](https://github.com/dryvist/ansible-proxmox-ai/issues/1704)) ([c94a078](https://github.com/dryvist/ansible-proxmox-ai/commit/c94a078247f1876211faf5fcb0252851c21cfc6d))
* schedule weekly voice-learn job ([#1673](https://github.com/dryvist/ansible-proxmox-ai/issues/1673)) ([cf96e1f](https://github.com/dryvist/ansible-proxmox-ai/commit/cf96e1ff948ce870526baffdb49006724a4747a1))


### Bug Fixes

* bound the codex_runner package install with a task timeout ([#1711](https://github.com/dryvist/ansible-proxmox-ai/issues/1711)) ([f58a9ca](https://github.com/dryvist/ansible-proxmox-ai/commit/f58a9ca70673b784a7a6feb2a116a9b3890a9fb7))
* bump Claude Code to 2.1.302 ([47ae4f2](https://github.com/dryvist/ansible-proxmox-ai/commit/47ae4f2fb66406a14044aae134ebd12c6afd8242))
* **ci:** scope secrets for shared Molecule workflow ([#1693](https://github.com/dryvist/ansible-proxmox-ai/issues/1693)) ([2b71e6a](https://github.com/dryvist/ansible-proxmox-ai/commit/2b71e6a690e617fe81ee847476eb44ddddca57b1))
* disable K2 Horizon MLX routes ([#1686](https://github.com/dryvist/ansible-proxmox-ai/issues/1686)) ([58d6cb2](https://github.com/dryvist/ansible-proxmox-ai/commit/58d6cb29b7c6e05f637469371c864e951f56f18e))
* **fabric_watchdog:** key cron watchdog alert titles on the job ([#1719](https://github.com/dryvist/ansible-proxmox-ai/issues/1719)) ([4ff2ba7](https://github.com/dryvist/ansible-proxmox-ai/commit/4ff2ba70c11ded8cda336f38881951239b9a2b77))
* **hermes_agent:** configure the dashboard auth provider ([#1717](https://github.com/dryvist/ansible-proxmox-ai/issues/1717)) ([8c26b0e](https://github.com/dryvist/ansible-proxmox-ai/commit/8c26b0ee7c386b67235dc308470e69af96744582))
* **hermes_agent:** guard dashboard auth settings and check the unit before its gates ([#1715](https://github.com/dryvist/ansible-proxmox-ai/issues/1715)) ([f1c4a4c](https://github.com/dryvist/ansible-proxmox-ai/commit/f1c4a4c6f38f38234763cc3bcc3d69eb9205a89f))
* **hermes_agent:** verify Node tarball against upstream checksums and guard restart marker ([#1710](https://github.com/dryvist/ansible-proxmox-ai/issues/1710)) ([ec6b17e](https://github.com/dryvist/ansible-proxmox-ai/commit/ec6b17e1764906b4765dea21d3e0fef3c3727bbf))
* **llm_gpu_serving:** install DCGM on every NVIDIA guest ([#1700](https://github.com/dryvist/ansible-proxmox-ai/issues/1700)) ([33f5ce5](https://github.com/dryvist/ansible-proxmox-ai/commit/33f5ce55464634e90252169a97ec7818384e9c18))
* **llm_router:** hold filelock at 3.32.7 for LiteLLM 1.105.1 ([#1721](https://github.com/dryvist/ansible-proxmox-ai/issues/1721)) ([2a77b89](https://github.com/dryvist/ansible-proxmox-ai/commit/2a77b898123a656b7f373cca628864c259c1e508))
* **llm_router:** hold filelock below 4 for LiteLLM ([#1706](https://github.com/dryvist/ansible-proxmox-ai/issues/1706)) ([93a7e4e](https://github.com/dryvist/ansible-proxmox-ai/commit/93a7e4eb7208c3ca532fcff939ae8ed3aa74f0c8))
* **llm-router:** enforce hashes for LiteLLM requirements ([f33ea27](https://github.com/dryvist/ansible-proxmox-ai/commit/f33ea27cfbb93e5f5d8420badcd96d6fab6c5af3))
* **llm-router:** restore a LiteLLM-compatible filelock pin ([#1682](https://github.com/dryvist/ansible-proxmox-ai/issues/1682)) ([69e4e48](https://github.com/dryvist/ansible-proxmox-ai/commit/69e4e488703f0f74abd17e7e64e4a35e3e398eb1))
* match the Browser Use gate on stable global-secrets page markers ([#1713](https://github.com/dryvist/ansible-proxmox-ai/issues/1713)) ([8976edd](https://github.com/dryvist/ansible-proxmox-ai/commit/8976edd8caf249b6e24db9f66cd15d16ca31a70e))
* **nvidia_gpu_guest:** create the DCGM exporter drop-in directory ([#1702](https://github.com/dryvist/ansible-proxmox-ai/issues/1702)) ([172fec5](https://github.com/dryvist/ansible-proxmox-ai/commit/172fec58c0c2bd5e33bca4bc75119fe0c2ad67c1))
* **nvidia_gpu_guest:** install DCGM on every NVIDIA guest ([#1699](https://github.com/dryvist/ansible-proxmox-ai/issues/1699)) ([ec45fe7](https://github.com/dryvist/ansible-proxmox-ai/commit/ec45fe72627f06a6dfdecfc945b192f98ffeb2e2))
* **run-ansible:** pass Ansible a comma-only limit ([#1728](https://github.com/dryvist/ansible-proxmox-ai/issues/1728)) ([e37852a](https://github.com/dryvist/ansible-proxmox-ai/commit/e37852afc6615ad774be3424e019965c40f32253))
* track released versions for pinned Git refs ([#1674](https://github.com/dryvist/ansible-proxmox-ai/issues/1674)) ([061356f](https://github.com/dryvist/ansible-proxmox-ai/commit/061356fb3dadaf4a17fd71b133e7e71bbdc182f7))

## [2.6.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.5.0...v2.6.0) (2026-10-23)


### Features

* add co-resident K2 Horizon trial route ([#1667](https://github.com/dryvist/ansible-proxmox-ai/issues/1667)) ([78ba4eb](https://github.com/dryvist/ansible-proxmox-ai/commit/78ba4ebc3d76d4b31ce01fbfdb8263618f8d8830))

## [2.5.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.4.6...v2.5.0) (2026-10-21)


### Features

* **llm-models:** add small profile model alternatives ([#1655](https://github.com/dryvist/ansible-proxmox-ai/issues/1655)) ([4064b66](https://github.com/dryvist/ansible-proxmox-ai/commit/4064b66110b85a476265abdc2db35bc99d86ba50))

## [2.4.6](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.4.5...v2.4.6) (2026-10-21)


### Bug Fixes

* **llm-router:** register the sandbox key from its own leaf ([#1617](https://github.com/dryvist/ansible-proxmox-ai/issues/1617)) ([46db065](https://github.com/dryvist/ansible-proxmox-ai/commit/46db065d3a95acf7015120f5724e300488f24ebf))

## [2.4.5](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.4.4...v2.4.5) (2026-10-21)


### Bug Fixes

* **hindsight_bank_dr:** allow extended job runtime ([#1651](https://github.com/dryvist/ansible-proxmox-ai/issues/1651)) ([7d1e3fd](https://github.com/dryvist/ansible-proxmox-ai/commit/7d1e3fdde177af3003c2c7bfaccd141c102ec7f6))
* **hindsight_bank_dr:** extend the job runtime ([7d1e3fd](https://github.com/dryvist/ansible-proxmox-ai/commit/7d1e3fdde177af3003c2c7bfaccd141c102ec7f6))

## [2.4.4](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.4.3...v2.4.4) (2026-10-20)


### Bug Fixes

* **llama_cpp:** register light-tier GGUF artifacts ([#1648](https://github.com/dryvist/ansible-proxmox-ai/issues/1648)) ([acfed38](https://github.com/dryvist/ansible-proxmox-ai/commit/acfed38ce400fb9b5f6215fbc1483b75402470ba))

## [2.4.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.4.2...v2.4.3) (2026-10-20)


### Bug Fixes

* **ci:** publish the registry artifact only on full version tags ([#1644](https://github.com/dryvist/ansible-proxmox-ai/issues/1644)) ([369817d](https://github.com/dryvist/ansible-proxmox-ai/commit/369817daa60af74de509f72bc0a00e8a4c2af6eb))

## [2.4.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.4.1...v2.4.2) (2026-10-20)


### Bug Fixes

* **deps:** require amazon.aws 11.3.0 without deprecated text imports ([#1638](https://github.com/dryvist/ansible-proxmox-ai/issues/1638)) ([b0888df](https://github.com/dryvist/ansible-proxmox-ai/commit/b0888df20f87655cdfe28df0ca37b02e042042bc))
* **llm-models:** register large-tier ids as disabled ([#1641](https://github.com/dryvist/ansible-proxmox-ai/issues/1641)) ([a4231f4](https://github.com/dryvist/ansible-proxmox-ai/commit/a4231f457c0da8e6c0b5735226561d946d52732c))

## [2.4.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.4.0...v2.4.1) (2026-10-20)


### Bug Fixes

* include localhost in effective Ansible limits ([#1635](https://github.com/dryvist/ansible-proxmox-ai/issues/1635)) ([79dbaed](https://github.com/dryvist/ansible-proxmox-ai/commit/79dbaede10e1f993232fb7dc5bc6a688e11fe6ce))

## [2.4.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.3.0...v2.4.0) (2026-10-20)


### Features

* **benchmark-run:** add cache-tier suites and telemetry ([#1607](https://github.com/dryvist/ansible-proxmox-ai/issues/1607)) ([7a07cdc](https://github.com/dryvist/ansible-proxmox-ai/commit/7a07cdcb258abcd5a3a84973e94281433ffbe314))
* **llama-cpp:** add MoE expert-offload profiles ([#1608](https://github.com/dryvist/ansible-proxmox-ai/issues/1608)) ([1436981](https://github.com/dryvist/ansible-proxmox-ai/commit/1436981a7ae2786176c394afa48bc89c7af1c196))
* **llm_gpu_serving:** configure Qwen3.8-27B for 96k and 11 slots ([#1622](https://github.com/dryvist/ansible-proxmox-ai/issues/1622)) ([71478c2](https://github.com/dryvist/ansible-proxmox-ai/commit/71478c2a6b9cdbe9abae76643c1223a912e2c663))
* **llm_router:** send enable_thinking true to local Qwen routes ([#1621](https://github.com/dryvist/ansible-proxmox-ai/issues/1621)) ([8762a55](https://github.com/dryvist/ansible-proxmox-ai/commit/8762a5593cc2209be9389194c27ab73cd9cbab8b))
* **vllm:** add Qwen3.8 KV offload profiles ([#1606](https://github.com/dryvist/ansible-proxmox-ai/issues/1606)) ([6c82538](https://github.com/dryvist/ansible-proxmox-ai/commit/6c82538c1539fd0b062f06558a5bce4906041ad6))


### Bug Fixes

* **benchmark-run:** include the cache run task so skipped suites keep the result ([#1620](https://github.com/dryvist/ansible-proxmox-ai/issues/1620)) ([aa45c57](https://github.com/dryvist/ansible-proxmox-ai/commit/aa45c57d332efaa88fb0156d43af69b226c2b1a7))
* **benchmark-run:** log KVO cell measurements ([#1616](https://github.com/dryvist/ansible-proxmox-ai/issues/1616)) ([c2bba2f](https://github.com/dryvist/ansible-proxmox-ai/commit/c2bba2f41df3968d1f928bcab971ff4212193b90))
* **benchmark-run:** make patch-metadata asserts boolean ([#1610](https://github.com/dryvist/ansible-proxmox-ai/issues/1610)) ([0d5b86d](https://github.com/dryvist/ansible-proxmox-ai/commit/0d5b86db5996c14e4cc7264c72d97b1b4a783af7))
* **benchmark-run:** read guest memory limits from the node cgroup ([#1619](https://github.com/dryvist/ansible-proxmox-ai/issues/1619)) ([b12a695](https://github.com/dryvist/ansible-proxmox-ai/commit/b12a695a196bd72c33d282f10d764c9561512ebe))
* **benchmark-run:** treat a skipped items checksum as absent ([#1612](https://github.com/dryvist/ansible-proxmox-ai/issues/1612)) ([39a1ef4](https://github.com/dryvist/ansible-proxmox-ai/commit/39a1ef40c877f9af97b44a13fdf56dab96855777))
* **llm-gpu-serving:** leave main-profile slot count out of co-resident validation ([#1629](https://github.com/dryvist/ansible-proxmox-ai/issues/1629)) ([ccf97bf](https://github.com/dryvist/ansible-proxmox-ai/commit/ccf97bfa24db5df40408906834fb7034d104322d))
* **llm-gpu-serving:** size the small co-resident engine reserve to the real device memory ([#1630](https://github.com/dryvist/ansible-proxmox-ai/issues/1630)) ([bc0c7be](https://github.com/dryvist/ansible-proxmox-ai/commit/bc0c7be8f9a9a9914e11dba1640279edaa4e426c))
* **llm-gpu-serving:** stop serving units outside the profile map before a download ([#1631](https://github.com/dryvist/ansible-proxmox-ai/issues/1631)) ([74680df](https://github.com/dryvist/ansible-proxmox-ai/commit/74680df0f480f3e0ab43c8b3afa534944314ae1a))
* **llm-models:** disable mimo-9b and move its aliases ([#1623](https://github.com/dryvist/ansible-proxmox-ai/issues/1623)) ([4d1a1b1](https://github.com/dryvist/ansible-proxmox-ai/commit/4d1a1b17b49cbfba831d4f4b05c612d5f6138f4a))
* **llm-router:** digest repeated database-exception alerts ([#1632](https://github.com/dryvist/ansible-proxmox-ai/issues/1632)) ([17bc1d6](https://github.com/dryvist/ansible-proxmox-ai/commit/17bc1d6b003f41ed5b1208f6e2d4dc6003912eb6))
* **llm-router:** keep local profiles out of shared fallback ladders by default ([#1624](https://github.com/dryvist/ansible-proxmox-ai/issues/1624)) ([311cf56](https://github.com/dryvist/ansible-proxmox-ai/commit/311cf569b293e586e746e18299bb59df0d35fd18))
* **llm-router:** restart through the role task ([1177656](https://github.com/dryvist/ansible-proxmox-ai/commit/1177656e68d6688f6fa43d88bb7f68edbc3eb625))
* **llm-router:** route restarts through the role task ([#1625](https://github.com/dryvist/ansible-proxmox-ai/issues/1625)) ([1177656](https://github.com/dryvist/ansible-proxmox-ai/commit/1177656e68d6688f6fa43d88bb7f68edbc3eb625))
* **model-store:** load the published inventory before seeding ([#1615](https://github.com/dryvist/ansible-proxmox-ai/issues/1615)) ([577d46b](https://github.com/dryvist/ansible-proxmox-ai/commit/577d46b577f2b0746973197b9ed6e780c8d98fcd))
* **nvidia-gpu-guest:** skip the DCGM exporter on Debian 13 guests ([#1611](https://github.com/dryvist/ansible-proxmox-ai/issues/1611)) ([1860385](https://github.com/dryvist/ansible-proxmox-ai/commit/1860385c69fb71e4751e458dab15d178812f2be7))
* **openbao_secrets:** fetch the sandbox-agent router key by default ([#1613](https://github.com/dryvist/ansible-proxmox-ai/issues/1613)) ([edd9f96](https://github.com/dryvist/ansible-proxmox-ai/commit/edd9f96296b61298b831bb149428f6d124a6affe))
* **openbao_secrets:** leave the sandbox-agent path unfetched until the apps grant exists ([#1614](https://github.com/dryvist/ansible-proxmox-ai/issues/1614)) ([ad25e67](https://github.com/dryvist/ansible-proxmox-ai/commit/ad25e6730a31fd4bf404dd849dcfc202e50f3cc5))


### Performance

* **llm_router:** materialize budget assertion projections ([#1628](https://github.com/dryvist/ansible-proxmox-ai/issues/1628)) ([e09d3eb](https://github.com/dryvist/ansible-proxmox-ai/commit/e09d3eb22cf60bdbe380877574085e7c689c81ba))

## [2.3.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.2.0...v2.3.0) (2026-10-18)


### Features

* add Flash-Next 128k eight-slot profile ([8825ac8](https://github.com/dryvist/ansible-proxmox-ai/commit/8825ac88ecb44679e65a894e227484ae97412d4f))
* add Flash-Next 128k eight-slot profile ([#1526](https://github.com/dryvist/ansible-proxmox-ai/issues/1526)) ([d574b47](https://github.com/dryvist/ansible-proxmox-ai/commit/d574b478a1821b2398085fe27622374b3e8c3188))
* add one-run model trial runner ([#1537](https://github.com/dryvist/ansible-proxmox-ai/issues/1537)) ([63f8d18](https://github.com/dryvist/ansible-proxmox-ai/commit/63f8d18826e9ea37f9b49cd447b025b1fa3e368f))
* add Qwen3.8 131k GPU profile ([#1580](https://github.com/dryvist/ansible-proxmox-ai/issues/1580)) ([fe22390](https://github.com/dryvist/ansible-proxmox-ai/commit/fe22390d51575168fdf37c05b50e8c588eb08c07))
* allow large artifacts to opt into batched llama.cpp ([e1e441b](https://github.com/dryvist/ansible-proxmox-ai/commit/e1e441bca7cd8e5b81e69321f8e54534d3b3e500))
* **benchmark-run:** add Semaphore suite runner ([#1576](https://github.com/dryvist/ansible-proxmox-ai/issues/1576)) ([4a723aa](https://github.com/dryvist/ansible-proxmox-ai/commit/4a723aa24726a7a345d087d16a7bc065a8b5a474))
* capture patch metadata for benchmark runs ([#1600](https://github.com/dryvist/ansible-proxmox-ai/issues/1600)) ([5baa8a2](https://github.com/dryvist/ansible-proxmox-ai/commit/5baa8a27da7c8defcf0091eec0ed0919023baec1))
* emit request timing logs for serving engines ([5adb038](https://github.com/dryvist/ansible-proxmox-ai/commit/5adb038acb62d0f5dd6b1cbebcc6246145229f31))
* **gpu:** add speculative matrix profiles ([#1510](https://github.com/dryvist/ansible-proxmox-ai/issues/1510)) ([5c53aff](https://github.com/dryvist/ansible-proxmox-ai/commit/5c53afff97cee8388d35bbace616257a1bd3ed7d))
* install GPU telemetry exporter ([#1504](https://github.com/dryvist/ansible-proxmox-ai/issues/1504)) ([514ae3f](https://github.com/dryvist/ansible-proxmox-ai/commit/514ae3f24811ececed61fd412bf14d97af82af89))
* install native DCGM exporter ([1e55ce5](https://github.com/dryvist/ansible-proxmox-ai/commit/1e55ce564865aae968a9393eb0b5a2b6aad7d399))
* **llamacpp:** add Nemotron Bolt profiles to shared serving ([#1571](https://github.com/dryvist/ansible-proxmox-ai/issues/1571)) ([fabe08a](https://github.com/dryvist/ansible-proxmox-ai/commit/fabe08ae72d4e3511e034e724b2aa4c24ad08dbe))
* **llm-gpu-serving:** render selected vLLM sweep profiles ([#1523](https://github.com/dryvist/ansible-proxmox-ai/issues/1523)) ([36a5675](https://github.com/dryvist/ansible-proxmox-ai/commit/36a5675985c0a5397951dfc54abd3005f52b5a70))
* **llm-model-trial:** add one-run model trials ([63f8d18](https://github.com/dryvist/ansible-proxmox-ai/commit/63f8d18826e9ea37f9b49cd447b025b1fa3e368f))
* **llm-router:** add local-first OpenCode Go routing ([#1506](https://github.com/dryvist/ansible-proxmox-ai/issues/1506)) ([f52df7e](https://github.com/dryvist/ansible-proxmox-ai/commit/f52df7edc13693da58a6fee6c36c651dcbb058c3))
* **llm-router:** add the private review alias to the PR review entry ([#1577](https://github.com/dryvist/ansible-proxmox-ai/issues/1577)) ([1291836](https://github.com/dryvist/ansible-proxmox-ai/commit/1291836e0c62b45c9209a4874a283295b59fc8e5))
* **llm-serving:** DCGM exporter for Vulkan guests and native request timing ([#1601](https://github.com/dryvist/ansible-proxmox-ai/issues/1601)) ([7074c42](https://github.com/dryvist/ansible-proxmox-ai/commit/7074c42beb135cc531c75f3b3cbdfb8e45118bf5))
* **nvidia-gpu-guest:** set opted-in fans to full speed ([#1528](https://github.com/dryvist/ansible-proxmox-ai/issues/1528)) ([d26cd24](https://github.com/dryvist/ansible-proxmox-ai/commit/d26cd24cb081bafdee7321b240fe106deee742a4))
* opt in registry artifacts for large batched llama.cpp ([#1509](https://github.com/dryvist/ansible-proxmox-ai/issues/1509)) ([e1e441b](https://github.com/dryvist/ansible-proxmox-ai/commit/e1e441bca7cd8e5b81e69321f8e54534d3b3e500))
* register MLX campaign artifacts ([29f0cf3](https://github.com/dryvist/ansible-proxmox-ai/commit/29f0cf310a36438beb96e6a65d22b23b00949726))
* register MLX campaign artifacts ([#1508](https://github.com/dryvist/ansible-proxmox-ai/issues/1508)) ([b0a0492](https://github.com/dryvist/ansible-proxmox-ai/commit/b0a0492233e75ddff492b06c3c375edd18434623))
* register revision-pinned MLX benchmark models ([4aa87bb](https://github.com/dryvist/ansible-proxmox-ai/commit/4aa87bb42ed8bcfc40884e1bf83141f09bac4f00))
* route selected profiles through shared llama.cpp serving ([#1583](https://github.com/dryvist/ansible-proxmox-ai/issues/1583)) ([7562e5c](https://github.com/dryvist/ansible-proxmox-ai/commit/7562e5c35a7e19284a036157ff49f0325123752b))
* run lm-eval campaign recipes ([#1507](https://github.com/dryvist/ansible-proxmox-ai/issues/1507)) ([937eff5](https://github.com/dryvist/ansible-proxmox-ai/commit/937eff5421e6b86db1d57cdb010e6afdebe3d671))
* **sglang:** add selector-driven serving ([#1511](https://github.com/dryvist/ansible-proxmox-ai/issues/1511)) ([c7dbf70](https://github.com/dryvist/ansible-proxmox-ai/commit/c7dbf70579e88602ee78c93911d1a814ade5d01e))
* **strata:** add Strata GPU serving and campaign support ([#1518](https://github.com/dryvist/ansible-proxmox-ai/issues/1518)) ([29d0efc](https://github.com/dryvist/ansible-proxmox-ai/commit/29d0efcc225541caadbe4ff4964dfe584d179e0f))
* **vllm_serving:** use native per-request metrics ([8c5a245](https://github.com/dryvist/ansible-proxmox-ai/commit/8c5a24522e1531d98e6a7f62127a86795c514ee1))
* **vllm:** add NVFP4 MTP profiles ([#1505](https://github.com/dryvist/ansible-proxmox-ai/issues/1505)) ([69a56d1](https://github.com/dryvist/ansible-proxmox-ai/commit/69a56d1fab51e62bc4ac1794b4b08a2aca73674d))
* **vllm:** add Qwen3.8 long-context sweep profiles ([#1542](https://github.com/dryvist/ansible-proxmox-ai/issues/1542)) ([d0d3516](https://github.com/dryvist/ansible-proxmox-ai/commit/d0d3516d410c88884c31681a2b5035e36a786513))
* **vllm:** add Qwen3.8 long-context sweep profiles ([#1555](https://github.com/dryvist/ansible-proxmox-ai/issues/1555)) ([2834475](https://github.com/dryvist/ansible-proxmox-ai/commit/2834475ec4b659a9a6e61a75b22726ef67a16350))
* **vllm:** add Qwen3.8 sweep profiles ([d0d3516](https://github.com/dryvist/ansible-proxmox-ai/commit/d0d3516d410c88884c31681a2b5035e36a786513))
* **vllm:** set long-context concurrency profiles ([#1568](https://github.com/dryvist/ansible-proxmox-ai/issues/1568)) ([0723fa9](https://github.com/dryvist/ansible-proxmox-ai/commit/0723fa95115e0e6764028e2e140902888f016da8))
* **vllm:** set long-context profile concurrency ceilings ([0723fa9](https://github.com/dryvist/ansible-proxmox-ai/commit/0723fa95115e0e6764028e2e140902888f016da8))


### Bug Fixes

* add GPU profile memory fit admission ([#1574](https://github.com/dryvist/ansible-proxmox-ai/issues/1574)) ([6703930](https://github.com/dryvist/ansible-proxmox-ai/commit/6703930a496e324a45ba8a0d1058c2e102b0e99f))
* **ansible:** require community.general 13.5 ([bc8760f](https://github.com/dryvist/ansible-proxmox-ai/commit/bc8760f1b22bac4d0d932c38b2e469e88a7529bf))
* **ansible:** require community.general 13.5 ([#1513](https://github.com/dryvist/ansible-proxmox-ai/issues/1513)) ([9277ffe](https://github.com/dryvist/ansible-proxmox-ai/commit/9277ffee771a68501dac5220eeaa6bf27fbd90b0))
* **benchmark-run:** include selected node in limited runs ([#1594](https://github.com/dryvist/ansible-proxmox-ai/issues/1594)) ([38774a4](https://github.com/dryvist/ansible-proxmox-ai/commit/38774a4fc8df82a5db03509b5eaa04940ac6ac9b))
* **benchmark-run:** quote the client status assertion ([#1584](https://github.com/dryvist/ansible-proxmox-ai/issues/1584)) ([f003a86](https://github.com/dryvist/ansible-proxmox-ai/commit/f003a86ac4eb6f6ded2fcec9755d5c7c2556be93))
* **benchmark-run:** report delegated Promptfoo results ([#1592](https://github.com/dryvist/ansible-proxmox-ai/issues/1592)) ([d9eea01](https://github.com/dryvist/ansible-proxmox-ai/commit/d9eea01447c524a1c8bb3a73a0f50e31ce2e9c30))
* **benchmark-run:** use absolute client tool paths ([#1588](https://github.com/dryvist/ansible-proxmox-ai/issues/1588)) ([fedc80f](https://github.com/dryvist/ansible-proxmox-ai/commit/fedc80fbeba38222987fb665b4f47618035782a9))
* **benchmark-run:** use the multi-arch vLLM CPU client image tag ([#1596](https://github.com/dryvist/ansible-proxmox-ai/issues/1596)) ([fa8b05d](https://github.com/dryvist/ansible-proxmox-ai/commit/fa8b05df2ee391c5d1f316372bd2129848789fc9))
* **campaign:** pin mlx-benchmarks to the MMLU-Pro quick suite ([#1522](https://github.com/dryvist/ansible-proxmox-ai/issues/1522)) ([4ed896a](https://github.com/dryvist/ansible-proxmox-ai/commit/4ed896aad62b1b6be2e05d668bf74d761a34bf9b))
* **ci:** cap the router dependency job at 5 minutes on pull requests ([#1582](https://github.com/dryvist/ansible-proxmox-ai/issues/1582)) ([d38bae7](https://github.com/dryvist/ansible-proxmox-ai/commit/d38bae7ff63eb3f653df1cf7ebf6a69bd0c1d53b))
* **ci:** cover router dependency timeout policy ([#1587](https://github.com/dryvist/ansible-proxmox-ai/issues/1587)) ([ece1cca](https://github.com/dryvist/ansible-proxmox-ai/commit/ece1ccaaf57f71dbe92474eb5fbf97b32e2ac689))
* **ci:** remove the unused Copilot workflow and cap the merge-gate timeout ([#1599](https://github.com/dryvist/ansible-proxmox-ai/issues/1599)) ([2c97fd2](https://github.com/dryvist/ansible-proxmox-ai/commit/2c97fd279e6413edf4cb5a969309c4a2ab3d9893))
* **deps:** pin homelab-contracts to a tagged release ([#1501](https://github.com/dryvist/ansible-proxmox-ai/issues/1501)) ([f26e16e](https://github.com/dryvist/ansible-proxmox-ai/commit/f26e16e1d86c61160edc19173588c0181b5bb6bd))
* **deps:** track homelab-contracts on its v5 major tag ([#1578](https://github.com/dryvist/ansible-proxmox-ai/issues/1578)) ([046ba5c](https://github.com/dryvist/ansible-proxmox-ai/commit/046ba5c82189e0709225f8572f81f675ecebdca9))
* **gpu-serving:** stop every installed serving unit on a profile switch ([#1538](https://github.com/dryvist/ansible-proxmox-ai/issues/1538)) ([3d1f44a](https://github.com/dryvist/ansible-proxmox-ai/commit/3d1f44a989b5430f75424dcc7ead4d9e67c8f169))
* **gpu:** dispatch selected engines with shared tag ([aab2ec7](https://github.com/dryvist/ansible-proxmox-ai/commit/aab2ec765d6205f73e01341403cf11bb2695195a))
* **gpu:** dispatch selected engines with shared tag ([#1512](https://github.com/dryvist/ansible-proxmox-ai/issues/1512)) ([6b9341c](https://github.com/dryvist/ansible-proxmox-ai/commit/6b9341ccf0aec6a39d8382c4dc5d1bd0fc15ca25))
* **hermes_agent:** make the Hermes converge idempotent on repeat runs ([#1503](https://github.com/dryvist/ansible-proxmox-ai/issues/1503)) ([684e63d](https://github.com/dryvist/ansible-proxmox-ai/commit/684e63d17be970ebf295f20ecf59e663a766ec34))
* include shared llama.cpp play under legacy tag ([#1591](https://github.com/dryvist/ansible-proxmox-ai/issues/1591)) ([e4387fd](https://github.com/dryvist/ansible-proxmox-ai/commit/e4387fd66b5837211ed8f9fe25e57ca2f8693d39))
* include shared llama.cpp play under llama_cpp tag ([e4387fd](https://github.com/dryvist/ansible-proxmox-ai/commit/e4387fd66b5837211ed8f9fe25e57ca2f8693d39))
* install dcgm exporter for nvidia vulkan serving ([9480065](https://github.com/dryvist/ansible-proxmox-ai/commit/94800658c2701e848c6c4cb9bff692ce9db893f6))
* **llama_cpp:** gate restart on active unit ([#1570](https://github.com/dryvist/ansible-proxmox-ai/issues/1570)) ([3e8d9de](https://github.com/dryvist/ansible-proxmox-ai/commit/3e8d9dee6003215a829f7af6c669ebb8b78243e2))
* **llm_gpu_serving:** reset vLLM venv ownership before installing ([#1520](https://github.com/dryvist/ansible-proxmox-ai/issues/1520)) ([391d43f](https://github.com/dryvist/ansible-proxmox-ai/commit/391d43fd25578072b932b87f9422069603fb6c63))
* **llm-gpu-serving:** define the vLLM profile port for legacy rendering ([#1527](https://github.com/dryvist/ansible-proxmox-ai/issues/1527)) ([4db95ff](https://github.com/dryvist/ansible-proxmox-ai/commit/4db95ff4afc195709ed19d1baa1899e87b114334))
* **llm-gpu-serving:** install ninja for runtime kernel builds ([#1531](https://github.com/dryvist/ansible-proxmox-ai/issues/1531)) ([503a1d1](https://github.com/dryvist/ansible-proxmox-ai/commit/503a1d1bfcb4614ffbfd64cdbee6bd24b22f001e))
* **llm-router:** exempt identity routes from alias checks ([b9efa94](https://github.com/dryvist/ansible-proxmox-ai/commit/b9efa94c99610c339ff6908e7ecbb0cda62a1e72))
* **llm-router:** filter stored roles by backend state ([#1515](https://github.com/dryvist/ansible-proxmox-ai/issues/1515)) ([4f3a7c1](https://github.com/dryvist/ansible-proxmox-ai/commit/4f3a7c19d255026ad81348a52d512ab570d49c84))
* **llm-router:** gate direct routes on GPU profile state ([#1521](https://github.com/dryvist/ansible-proxmox-ai/issues/1521)) ([5b541eb](https://github.com/dryvist/ansible-proxmox-ai/commit/5b541eb71c881eb9826ea842b03849e43b4c0262))
* **llm-router:** gate direct routes with GPU profiles ([eba6373](https://github.com/dryvist/ansible-proxmox-ai/commit/eba637315c57bcd26ef1cb9b852cfa821c98c3a3))
* **llm-router:** retire DB deployments on disabled GPU profiles ([4f3a7c1](https://github.com/dryvist/ansible-proxmox-ai/commit/4f3a7c19d255026ad81348a52d512ab570d49c84))
* **llm-router:** retire Qwen3-Coder-30B and fall back large to primary ([#1550](https://github.com/dryvist/ansible-proxmox-ai/issues/1550)) ([662e81d](https://github.com/dryvist/ansible-proxmox-ai/commit/662e81def963b745f4248b028d833d93e6f6e7ce))
* **llm-router:** route judge through ZDR ladder ([#1569](https://github.com/dryvist/ansible-proxmox-ai/issues/1569)) ([73e3e5e](https://github.com/dryvist/ansible-proxmox-ai/commit/73e3e5ebcf1ab712e5bf7ea0fe1319dd08ec023e))
* retire legacy swap before shared profile selection ([#1595](https://github.com/dryvist/ansible-proxmox-ai/issues/1595)) ([6faa441](https://github.com/dryvist/ansible-proxmox-ai/commit/6faa441435fbd8831cc2104795cc281e24958e72))
* select profile guests whose engine identity is null ([#1589](https://github.com/dryvist/ansible-proxmox-ai/issues/1589)) ([c763748](https://github.com/dryvist/ansible-proxmox-ai/commit/c7637483ba7b4ead5a2b2e809a0942adf768c9b1))
* **serving:** include optional fan-control tasks ([#1545](https://github.com/dryvist/ansible-proxmox-ai/issues/1545)) ([f24ab05](https://github.com/dryvist/ansible-proxmox-ai/commit/f24ab05ae25b04233fd65b2fb417f7618fc81f9a))
* skip engine probes for echo smoke suite ([#1590](https://github.com/dryvist/ansible-proxmox-ai/issues/1590)) ([12b317c](https://github.com/dryvist/ansible-proxmox-ai/commit/12b317cafccc0f9013d9d1ff27e3ca279c43d681))
* **tests:** drop a redundant registry literal from the auxiliary routing test ([#1502](https://github.com/dryvist/ansible-proxmox-ai/issues/1502)) ([182bb0e](https://github.com/dryvist/ansible-proxmox-ai/commit/182bb0e1b81171405e1d137b5b25aa24279c83ef))
* use a root cache when no model cache mount is declared ([#1593](https://github.com/dryvist/ansible-proxmox-ai/issues/1593)) ([73da260](https://github.com/dryvist/ansible-proxmox-ai/commit/73da260d8f24b1c693d16f987be2b99572498840))
* validate MLX artifact metadata and campaign rendering ([f59778b](https://github.com/dryvist/ansible-proxmox-ai/commit/f59778b28afee3e0eaf433898e6422c4552c7e80))


### Performance

* **llm_router:** materialize derived router inputs once per play ([#1573](https://github.com/dryvist/ansible-proxmox-ai/issues/1573)) ([317a8be](https://github.com/dryvist/ansible-proxmox-ai/commit/317a8be7c276ef38d03b5666974c5f7cb678e4f2))
* **llm-router:** bind expensive derived values once in the config render ([#1548](https://github.com/dryvist/ansible-proxmox-ai/issues/1548)) ([e3a0976](https://github.com/dryvist/ansible-proxmox-ai/commit/e3a097651d6813417e20532fb2465f508817824a))
* **llm-router:** evaluate router projections once per render ([#1579](https://github.com/dryvist/ansible-proxmox-ai/issues/1579)) ([5bca96b](https://github.com/dryvist/ansible-proxmox-ai/commit/5bca96b44320a149d34ab3729e58984f5c26ed32))
* **llm-router:** render config in parallel and roll only pending restarts ([#1539](https://github.com/dryvist/ansible-proxmox-ai/issues/1539)) ([eefffed](https://github.com/dryvist/ansible-proxmox-ai/commit/eefffedbd6b276efd711048480fafd78ea3c4656))

## [2.2.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.1.0...v2.2.0) (2026-10-15)


### Features

* **hermes_agent:** forward systemd lifecycle lines for hermes units ([#1455](https://github.com/dryvist/ansible-proxmox-ai/issues/1455)) ([31bb456](https://github.com/dryvist/ansible-proxmox-ai/commit/31bb456b615244545c2d60205465ce6706974d93))
* **hermes_agent:** pin auxiliary tasks to the router ([#1494](https://github.com/dryvist/ansible-proxmox-ai/issues/1494)) ([4c1ed71](https://github.com/dryvist/ansible-proxmox-ai/commit/4c1ed711c4be1165ed78171e1aec93f8ad32e6e2))
* **hermes_agent:** set chunk-only retain extraction on the Splunk memory bank ([#1493](https://github.com/dryvist/ansible-proxmox-ai/issues/1493)) ([ece7948](https://github.com/dryvist/ansible-proxmox-ai/commit/ece7948cbb98a8cce82795faa66a42ad67742ea5))
* **laya_systemone:** serve the English classifier ([#1451](https://github.com/dryvist/ansible-proxmox-ai/issues/1451)) ([a452287](https://github.com/dryvist/ansible-proxmox-ai/commit/a4522873bff107d24be2b0ad31b88ec96e930f9b))
* **llm_gpu_serving:** serve the small profile with llama.cpp ([#1485](https://github.com/dryvist/ansible-proxmox-ai/issues/1485)) ([729b387](https://github.com/dryvist/ansible-proxmox-ai/commit/729b387c753364f5d084a8f97c21fab45a5f3cb2))
* **llm_router:** read the router probe paths from the published inventory constants ([#1480](https://github.com/dryvist/ansible-proxmox-ai/issues/1480)) ([cf0b2bf](https://github.com/dryvist/ansible-proxmox-ai/commit/cf0b2bfc9c56580f338384c0419a573431367d18))
* **llm-router:** report model rows and key aliases at converge ([#1461](https://github.com/dryvist/ansible-proxmox-ai/issues/1461)) ([2d2069a](https://github.com/dryvist/ansible-proxmox-ai/commit/2d2069a42c88ea2e0edcda6523a4ebadab9cf956))
* **llm-router:** report the running LiteLLM version in the converge output ([#1454](https://github.com/dryvist/ansible-proxmox-ai/issues/1454)) ([ada45c0](https://github.com/dryvist/ansible-proxmox-ai/commit/ada45c09b803d52c679f86c315f52f75a4972348))
* **phoenix_docker:** add the postgres exporter sidecar ([f9a1b89](https://github.com/dryvist/ansible-proxmox-ai/commit/f9a1b8963c7f8f3f57bdd1fd37ea1fce7b2778b2))
* **phoenix_docker:** add the postgres exporter sidecar ([#1477](https://github.com/dryvist/ansible-proxmox-ai/issues/1477)) ([22b7e75](https://github.com/dryvist/ansible-proxmox-ai/commit/22b7e7597e3421117c3ad8bf5c46d286f43803d3))
* **phoenix_docker:** dump the database before a compose change ([#1481](https://github.com/dryvist/ansible-proxmox-ai/issues/1481)) ([72cf154](https://github.com/dryvist/ansible-proxmox-ai/commit/72cf1546fa5a81fb26b2e996cf4c3eca340ea305))
* **phoenix_docker:** run the pre-change database dump detached ([fb6174e](https://github.com/dryvist/ansible-proxmox-ai/commit/fb6174e9468c614ced9961573a70e65ea510e41f))
* **phoenix_docker:** run the pre-change database dump detached ([#1487](https://github.com/dryvist/ansible-proxmox-ai/issues/1487)) ([167744d](https://github.com/dryvist/ansible-proxmox-ai/commit/167744d10d57a607d25503cf185f7d89cb75d87f))
* **phoenix_docker:** update the Phoenix image to version-20.21.3 ([265fc97](https://github.com/dryvist/ansible-proxmox-ai/commit/265fc97d8819055a4ac948d2d2fbe3e6115ef5b3))
* **phoenix_docker:** update the Phoenix image to version-20.21.3 ([#1469](https://github.com/dryvist/ansible-proxmox-ai/issues/1469)) ([1306a7f](https://github.com/dryvist/ansible-proxmox-ai/commit/1306a7fcca27f33e333662c131c76f43b1e6fb8d))


### Bug Fixes

* **fabric_watchdog:** derive tier probe targets from the capability projection ([#1472](https://github.com/dryvist/ansible-proxmox-ai/issues/1472)) ([ccea630](https://github.com/dryvist/ansible-proxmox-ai/commit/ccea630665d33610d9c53a132902c7a8ff0dfd1d))
* **hermes_agent:** budget the llm-stats-hourly prompt ([#1459](https://github.com/dryvist/ansible-proxmox-ai/issues/1459)) ([080b5e1](https://github.com/dryvist/ansible-proxmox-ai/commit/080b5e184f7491883403f9cbd6a45e30cbd72525))
* **hermes_agent:** cap each Hindsight recall gate attempt ([e3448bb](https://github.com/dryvist/ansible-proxmox-ai/commit/e3448bb4ff280f50c1b9463dc097a4a417dfbd1d))
* **hermes_agent:** cap each Hindsight recall gate attempt ([#1486](https://github.com/dryvist/ansible-proxmox-ai/issues/1486)) ([72fcad6](https://github.com/dryvist/ansible-proxmox-ai/commit/72fcad60d3b2a66f622950ffbc28abea9554902b))
* **hermes_agent:** leave gateway restarts to the input digest after the config deploy ([#1491](https://github.com/dryvist/ansible-proxmox-ai/issues/1491)) ([ef7fe28](https://github.com/dryvist/ansible-proxmox-ai/commit/ef7fe28784b628e2ad3d6bc0489df5fae599b070))
* **hermes_agent:** make the cron-pause name-match condition a real boolean ([#1468](https://github.com/dryvist/ansible-proxmox-ai/issues/1468)) ([43af186](https://github.com/dryvist/ansible-proxmox-ai/commit/43af1869dd87cb6edb0556005577a8363c071b99))
* **hermes_agent:** make the Hindsight prefetch and stop-classifier patches idempotent ([#1492](https://github.com/dryvist/ansible-proxmox-ai/issues/1492)) ([dca10d1](https://github.com/dryvist/ansible-proxmox-ai/commit/dca10d1831bdca5c47cca2b9ed0b98a93ced3782))
* **hermes_agent:** make the stats cron final response the report ([#1470](https://github.com/dryvist/ansible-proxmox-ai/issues/1470)) ([19d4d54](https://github.com/dryvist/ansible-proxmox-ai/commit/19d4d54ea7ab618cbc5e918b00edfb1c242d827a))
* **hermes_agent:** mark stats memory entries so the previous report is recalled ([67df4b4](https://github.com/dryvist/ansible-proxmox-ai/commit/67df4b41867f6ffe6eefb21c42dcc044aab5537b))
* **hermes_agent:** mark stats memory entries so the previous report is recalled ([#1482](https://github.com/dryvist/ansible-proxmox-ai/issues/1482)) ([eb96452](https://github.com/dryvist/ansible-proxmox-ai/commit/eb96452d9486a979803a849c2e7b83e6433c5311))
* **hermes_agent:** name the stats cron memory tools and cap its tool calls ([#1467](https://github.com/dryvist/ansible-proxmox-ai/issues/1467)) ([43dba4b](https://github.com/dryvist/ansible-proxmox-ai/commit/43dba4b91a920597d5e6e9f779d03f3a7a5494f7))
* **hermes_agent:** page the unit alert only on start-limit-hit ([#1458](https://github.com/dryvist/ansible-proxmox-ai/issues/1458)) ([86b8467](https://github.com/dryvist/ansible-proxmox-ai/commit/86b84679ed0feb9835fa6281c81d53f0c228563b))
* **hermes_agent:** pause retired crons in every profile store ([#1471](https://github.com/dryvist/ansible-proxmox-ai/issues/1471)) ([1b13b8d](https://github.com/dryvist/ansible-proxmox-ai/commit/1b13b8dd9c5a4ff18f55f935e305e4d6421dc3fd))
* **hermes_agent:** report AppRole logins and the studio install as unchanged on repeat runs ([#1490](https://github.com/dryvist/ansible-proxmox-ai/issues/1490)) ([42a5627](https://github.com/dryvist/ansible-proxmox-ai/commit/42a5627fc4e75b2be4d28e3cb865078d329526b8))
* **hermes_agent:** require the stats cron report to be the last message ([dd107ec](https://github.com/dryvist/ansible-proxmox-ai/commit/dd107ec8b6ca5981001ee18057ef37834ad46ff8))
* **hermes_agent:** require the stats cron report to be the last message ([#1478](https://github.com/dryvist/ansible-proxmox-ai/issues/1478)) ([cef1fc3](https://github.com/dryvist/ansible-proxmox-ai/commit/cef1fc389d29b4769558349829640fa1b45dea9a))
* **hermes_agent:** restart the gateway only when its input contents change ([267396c](https://github.com/dryvist/ansible-proxmox-ai/commit/267396cf90172e0398fdbf9e535e999efb4a9b91))
* **hermes_agent:** restart the gateway only when its input contents change ([#1484](https://github.com/dryvist/ansible-proxmox-ai/issues/1484)) ([609187d](https://github.com/dryvist/ansible-proxmox-ai/commit/609187d47686e450a2c6203c92a9c43ac031b879))
* **hermes_agent:** seed the stats cron with validated bounded queries ([#1475](https://github.com/dryvist/ansible-proxmox-ai/issues/1475)) ([926e56d](https://github.com/dryvist/ansible-proxmox-ai/commit/926e56da3690ed59c06259709cf6dea9a2fcb6d5))
* **hermes_agent:** treat a skipped installer checkout as unchanged ([#1479](https://github.com/dryvist/ansible-proxmox-ai/issues/1479)) ([b5a7a3e](https://github.com/dryvist/ansible-proxmox-ai/commit/b5a7a3e5abea936107d01d81705f11df1d8c7f21))
* **hermes_agent:** use dest for the restart marker copy ([a0feb75](https://github.com/dryvist/ansible-proxmox-ai/commit/a0feb75bd064cd86312a287d9d7aa3e763f5dba7))
* **hindsight_bank_dr:** resolve the container name without the docker role defaults ([#1474](https://github.com/dryvist/ansible-proxmox-ai/issues/1474)) ([98db8a3](https://github.com/dryvist/ansible-proxmox-ai/commit/98db8a3ae0783cdaeb004a79fc44c90d813ce19b))
* **inventory:** serve the small GPU guest through the legacy GPU serving play ([#1488](https://github.com/dryvist/ansible-proxmox-ai/issues/1488)) ([3f28abf](https://github.com/dryvist/ansible-proxmox-ai/commit/3f28abf9547085d5b1675c22bf70e4947ea848b8))
* **llm_router:** compare only registered MCP server names in the key drift check ([#1460](https://github.com/dryvist/ansible-proxmox-ai/issues/1460)) ([0acd59f](https://github.com/dryvist/ansible-proxmox-ai/commit/0acd59f7994bdc3416b4d1374dd5e336b5933c64))
* **llm_router:** project an all-unregistered MCP grant as LiteLLM stores it ([#1496](https://github.com/dryvist/ansible-proxmox-ai/issues/1496)) ([49e0318](https://github.com/dryvist/ansible-proxmox-ai/commit/49e0318db03e962f0a21ba4761687a7dafa3b14f))
* **llm_router:** remove false positives from the router drift check ([#1457](https://github.com/dryvist/ansible-proxmox-ai/issues/1457)) ([#1457](https://github.com/dryvist/ansible-proxmox-ai/issues/1457)) ([3025964](https://github.com/dryvist/ansible-proxmox-ai/commit/3025964141d9b037ee8fbe3a82b98245a1ef0673))
* **llm_router:** resolve environment markers in the drift settings baseline ([#1463](https://github.com/dryvist/ansible-proxmox-ai/issues/1463)) ([e448aae](https://github.com/dryvist/ansible-proxmox-ai/commit/e448aae96a6f00a07bc0dde3d51fe2d6a7eaaf42))
* **llm_router:** treat an absent rotate alias as already deleted ([#1495](https://github.com/dryvist/ansible-proxmox-ai/issues/1495)) ([f5f8b37](https://github.com/dryvist/ansible-proxmox-ai/commit/f5f8b37ecbf7f7eb2fd05a5ce6cc2330553032aa))
* **llm-gpu:** set the small GPU guest model cache mount path ([#1489](https://github.com/dryvist/ansible-proxmox-ai/issues/1489)) ([d37c103](https://github.com/dryvist/ansible-proxmox-ai/commit/d37c1039f543c89a15ae3bcdd9d3ea32d42c1de1))
* **renovate:** track Phoenix version-prefixed image tags ([aad0c1f](https://github.com/dryvist/ansible-proxmox-ai/commit/aad0c1fa6549877155fc260538e319a920e362d5))


### Performance

* **hermes_agent:** gate disabled cron pauses with the collected cron list ([#1462](https://github.com/dryvist/ansible-proxmox-ai/issues/1462)) ([4ba761d](https://github.com/dryvist/ansible-proxmox-ai/commit/4ba761d6496888113238671be5d159317ffe1dcd))
* **hermes_agent:** reuse the cron snapshots in the enqueuer reconcile ([#1464](https://github.com/dryvist/ansible-proxmox-ai/issues/1464)) ([088d118](https://github.com/dryvist/ansible-proxmox-ai/commit/088d118c510392bb1a22f19703f437936dd19bad))
* **inventory:** limit tofu_data propagation to selected hosts ([#1465](https://github.com/dryvist/ansible-proxmox-ai/issues/1465)) ([33d4d22](https://github.com/dryvist/ansible-proxmox-ai/commit/33d4d226506ed729682a75cfdfbdf94ae9db5ad1))

## [2.1.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v2.0.0...v2.1.0) (2026-10-14)


### Features

* **hermes_agent:** export gateway health metrics over OTLP ([#1444](https://github.com/dryvist/ansible-proxmox-ai/issues/1444)) ([d849e94](https://github.com/dryvist/ansible-proxmox-ai/commit/d849e94f0282e51df192be1069a2f618a0c88f09))
* **phoenix_docker:** restart the app container on request ([#1449](https://github.com/dryvist/ansible-proxmox-ai/issues/1449)) ([0d1af36](https://github.com/dryvist/ansible-proxmox-ai/commit/0d1af36e1d27d6fd879d60846bc49c1365f09af4))


### Bug Fixes

* **clickhouse_docker:** stop granting to the entrypoint-defined app user ([#1441](https://github.com/dryvist/ansible-proxmox-ai/issues/1441)) ([8d81c58](https://github.com/dryvist/ansible-proxmox-ai/commit/8d81c58fbae0f4b110c7da5b5ed3943021558d34))
* **hermes_agent:** install the pinned OTLP packages into the Hermes venv ([#1452](https://github.com/dryvist/ansible-proxmox-ai/issues/1452)) ([9891143](https://github.com/dryvist/ansible-proxmox-ai/commit/98911439651f7c8abd1f80186b26566be16c3fbd))
* **hermes_agent:** restart a gateway older than its deployed inputs ([730ce30](https://github.com/dryvist/ansible-proxmox-ai/commit/730ce30993d1b73fdc2150ef493e9fea2de9fbb3))
* **hermes_agent:** restart a gateway older than its deployed inputs ([#1450](https://github.com/dryvist/ansible-proxmox-ai/issues/1450)) ([3515a99](https://github.com/dryvist/ansible-proxmox-ai/commit/3515a991940cf15f4b0e5661174a1273cadf80eb))
* **llm_router:** fetch the pinned price map during check runs ([19f3b69](https://github.com/dryvist/ansible-proxmox-ai/commit/19f3b697fdc8985b7283f11847a9235d3fe35f5e))
* **llm_router:** fetch the pinned price map during check runs ([#1443](https://github.com/dryvist/ansible-proxmox-ai/issues/1443)) ([14fef09](https://github.com/dryvist/ansible-proxmox-ai/commit/14fef09d7487e052cdea9ab1fa48bd1e447d099e))
* **llm_router:** remove the direct Langfuse callback ([#1442](https://github.com/dryvist/ansible-proxmox-ai/issues/1442)) ([4962f11](https://github.com/dryvist/ansible-proxmox-ai/commit/4962f11ec0c43f3c1cc121d01cdf6319dd6515f8))
* **roles:** run read-only HTTP lookups during check runs ([#1445](https://github.com/dryvist/ansible-proxmox-ai/issues/1445)) ([abfb6ec](https://github.com/dryvist/ansible-proxmox-ai/commit/abfb6ecd4dde17f287abbca2d12f4ee244734dff))

## [2.0.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v1.2.0...v2.0.0) (2026-10-13)


### Features

* **agentgateway_docker:** require the owner's agent key on owned system routes ([62e3125](https://github.com/dryvist/ansible-proxmox-ai/commit/62e31258bfe3b0736d6d948327c9ef565ee3eaf1))
* **agentgateway_docker:** require the owner's agent key on owned system routes ([#1382](https://github.com/dryvist/ansible-proxmox-ai/issues/1382)) ([c586725](https://github.com/dryvist/ansible-proxmox-ai/commit/c586725e6b2bfc6f269c64f0158f0e9d479420a0))
* **agentgateway:** add the Nautobot OpenAPI target ([#1392](https://github.com/dryvist/ansible-proxmox-ai/issues/1392)) ([45a24d2](https://github.com/dryvist/ansible-proxmox-ai/commit/45a24d29242e0d3eda97b7bf81feb6b6b426b347))
* **agentgateway:** define Nautobot OpenAPI read allowlist ([81d1a2f](https://github.com/dryvist/ansible-proxmox-ai/commit/81d1a2fb5658f75d8d5d1b6363d52a7133c05fe9))
* **agentgateway:** fetch filtered Nautobot OpenAPI schema ([3c8dace](https://github.com/dryvist/ansible-proxmox-ai/commit/3c8dace1f39bb7d9383c7feda66bfa67083d1bc8))
* **agentgateway:** route Nautobot through OpenAPI target ([a456b38](https://github.com/dryvist/ansible-proxmox-ai/commit/a456b38e197ca3dce6cac614ff88504e66769805))
* **ansible:** split GPU serving engines into dedicated roles ([eb4e122](https://github.com/dryvist/ansible-proxmox-ai/commit/eb4e1227ee786c48026d459cbaf498305244082e))
* **benchmarks:** prepare Stage 0 model artifacts and evaluator dispatch ([f179a19](https://github.com/dryvist/ansible-proxmox-ai/commit/f179a19a131177ae20404612709ab3a2019b3544))
* **clickhouse_docker:** converge the dedicated ClickHouse guest and let Langfuse select it ([9481d0d](https://github.com/dryvist/ansible-proxmox-ai/commit/9481d0d2f9f034800be78ee178a2d9b42f87bd00))
* **clickhouse_docker:** converge the dedicated ClickHouse guest and let Langfuse select it ([#1373](https://github.com/dryvist/ansible-proxmox-ai/issues/1373)) ([e9b9a5b](https://github.com/dryvist/ansible-proxmox-ai/commit/e9b9a5bb30079c08551335456f01a1be51ad7d2a))
* **clickhouse:** allow native backup destinations and render dedicated server logging ([#1414](https://github.com/dryvist/ansible-proxmox-ai/issues/1414)) ([47c393f](https://github.com/dryvist/ansible-proxmox-ai/commit/47c393fa823bb7aebd87dc492d50e7712991efc3))
* declare local agent event callers ([a8a587d](https://github.com/dryvist/ansible-proxmox-ai/commit/a8a587d220201d30fb6adb8013e6d69eaaa0659b))
* declare local event agent callers ([d20f415](https://github.com/dryvist/ansible-proxmox-ai/commit/d20f4150744cd409e548fdade261bbdaade4f74b))
* **hermes_agent:** add daily promotion-drift cron ([#1411](https://github.com/dryvist/ansible-proxmox-ai/issues/1411)) ([7f52fd6](https://github.com/dryvist/ansible-proxmox-ai/commit/7f52fd66fafb106b3b72baa7b8e37649bce3edd7))
* **hermes_agent:** add opt-in native A2A listener and peers ([#1343](https://github.com/dryvist/ansible-proxmox-ai/issues/1343)) ([c81a893](https://github.com/dryvist/ansible-proxmox-ai/commit/c81a893d6be3ed1503d250974ab80ce53616687a))
* **hermes_agent:** add the hourly local-LLM stats cron ([2f6d2dd](https://github.com/dryvist/ansible-proxmox-ai/commit/2f6d2dd3d43fa5fb576d3d1dd2b785732b478522))
* **hermes_agent:** add the Kanban orchestrator profile ([392a028](https://github.com/dryvist/ansible-proxmox-ai/commit/392a028d9d354549bab1ae43feee582a7f71c873))
* **hermes_agent:** apply context limits from the nix-hermes bundle ([6512dd0](https://github.com/dryvist/ansible-proxmox-ai/commit/6512dd00f0d50307e56a8b6f180150ceadc89876))
* **hermes_agent:** derive roster identity and Slack channels ([4974384](https://github.com/dryvist/ansible-proxmox-ai/commit/49743848a14e74e25b2ca9c45e603a1d149f4253))
* **hermes_agent:** derive roster identity and Slack channels ([#1352](https://github.com/dryvist/ansible-proxmox-ai/issues/1352)) ([a4c968a](https://github.com/dryvist/ansible-proxmox-ai/commit/a4c968a492cd9a195bec8f66a2ca722928948550))
* **hermes_agent:** hourly local-LLM stats cron with Slack reaction feedback ([#1404](https://github.com/dryvist/ansible-proxmox-ai/issues/1404)) ([9c0b5e7](https://github.com/dryvist/ansible-proxmox-ai/commit/9c0b5e75231d8507833a4cf711708ec5f3308915))
* **hermes_agent:** let a profile entry pick its own Hindsight bank ([a23587f](https://github.com/dryvist/ansible-proxmox-ai/commit/a23587f9cda8962002675cecbe1cfbe52c3f8415))
* **hermes_agent:** limit Kanban to routed profile Cron calls ([0515db2](https://github.com/dryvist/ansible-proxmox-ai/commit/0515db2e1757830f251d1ffca0ea0e714cb9b593))
* **hermes_agent:** orchestrator profile, scoped Kanban, and bundle context limits ([#1395](https://github.com/dryvist/ansible-proxmox-ai/issues/1395)) ([a9cab22](https://github.com/dryvist/ansible-proxmox-ai/commit/a9cab22af2155a014a8aac769680b3c15cc71c04))
* **hermes_agent:** render owned MCP servers with the agent gateway key ([e301e18](https://github.com/dryvist/ansible-proxmox-ai/commit/e301e180ca2389282d75368ad71e40bf52cc59d5))
* **hermes_agent:** render owned MCP servers with the agent gateway key ([#1366](https://github.com/dryvist/ansible-proxmox-ai/issues/1366)) ([aaec760](https://github.com/dryvist/ansible-proxmox-ai/commit/aaec7602439c837ea10b4185312e024ce719832a))
* **hermes_agent:** render Splunk MCP credentials for the owner only ([ecdcdde](https://github.com/dryvist/ansible-proxmox-ai/commit/ecdcdde054fdd405f8564da6365880864dbfa134))
* **hermes_agent:** render Splunk MCP credentials for the owner only ([#1368](https://github.com/dryvist/ansible-proxmox-ai/issues/1368)) ([6158f0f](https://github.com/dryvist/ansible-proxmox-ai/commit/6158f0fdb7f50e4feb0e59966cfa2b2e428a30de))
* **hermes_agent:** replace splunk-license cron with splunk-health ([#1251](https://github.com/dryvist/ansible-proxmox-ai/issues/1251)) ([263d1d8](https://github.com/dryvist/ansible-proxmox-ai/commit/263d1d8a32fa5a515282e1e4c89f40d7f79a6e52))
* **hermes_agent:** require mounted roster home directories ([#1416](https://github.com/dryvist/ansible-proxmox-ai/issues/1416)) ([300ec67](https://github.com/dryvist/ansible-proxmox-ai/commit/300ec67e7e34731a29046fa1a2b351ef3bede848))
* **hermes_agent:** route Slack reactions on bot posts to the agent ([22c29b6](https://github.com/dryvist/ansible-proxmox-ai/commit/22c29b61eddaa51062cf4cd305e1fc31c0f946f2))
* **hermes_agent:** route Splunk cron jobs by roster owner ([#1356](https://github.com/dryvist/ansible-proxmox-ai/issues/1356)) ([bba293c](https://github.com/dryvist/ansible-proxmox-ai/commit/bba293cd19a701ee8b307ef6c7e425508e046f1f))
* **hermes-agent:** pin nix-hermes v0.21.0 and source profile SOUL addenda from the bundle ([#1405](https://github.com/dryvist/ansible-proxmox-ai/issues/1405)) ([c2a1c6d](https://github.com/dryvist/ansible-proxmox-ai/commit/c2a1c6df1823c42257888d859fb610620aadcf96))
* **hermes-agent:** source profile SOUL addenda from bundle ([2e2e8de](https://github.com/dryvist/ansible-proxmox-ai/commit/2e2e8de549764ac5e40147d02b3ef7e9791ebacb))
* **hermes:** fast local bot-PR triage for manual repos ([#1325](https://github.com/dryvist/ansible-proxmox-ai/issues/1325)) ([0861ba1](https://github.com/dryvist/ansible-proxmox-ai/commit/0861ba19a3043fc5f1ad261a985ffc6e8baafbab))
* **hermes:** let direct cron jobs pin a model and provider ([59c20aa](https://github.com/dryvist/ansible-proxmox-ai/commit/59c20aa2265b45b79937112b7bf448078119ba72))
* **hermes:** run bot-pr-triage every 15 minutes on the review-local model ([29b42e7](https://github.com/dryvist/ansible-proxmox-ai/commit/29b42e739ac136a5d7aee8b74267f4187b582221))
* **hermes:** seed and register the orchestrator profile router key ([605608f](https://github.com/dryvist/ansible-proxmox-ai/commit/605608fb91e31fd3b146cef9acf10e7ee8aae6ef))
* **hermes:** seed and register the orchestrator profile router key ([#1407](https://github.com/dryvist/ansible-proxmox-ai/issues/1407)) ([4639c8b](https://github.com/dryvist/ansible-proxmox-ai/commit/4639c8b9b37001cb5f46b6690f5d2095ae58029d))
* **inventory:** bind roster agents in the Hermes inventory ([#1348](https://github.com/dryvist/ansible-proxmox-ai/issues/1348)) ([ed3d7e4](https://github.com/dryvist/ansible-proxmox-ai/commit/ed3d7e47e2611953beb8b0a26161260b9b1dc656))
* **langfuse_docker:** seed Stage 0 evaluation data ([a2accbf](https://github.com/dryvist/ansible-proxmox-ai/commit/a2accbf7172454b2089de66881088d0984ae4190))
* **langfuse:** enable trusted code evaluator dispatch ([6edb7e7](https://github.com/dryvist/ansible-proxmox-ai/commit/6edb7e79a1134bf0b5ccf19ebe2d54331047935d))
* **langfuse:** enable trusted code evaluator dispatch ([e314ed3](https://github.com/dryvist/ansible-proxmox-ai/commit/e314ed30291277aaf506c6fc51c6cb3cd15ac20d))
* **langfuse:** pin Stage 0 evaluation data locally ([da5822c](https://github.com/dryvist/ansible-proxmox-ai/commit/da5822c1341aded1792a0f9c01948d95e57158f6))
* **llm_gpu_serving:** serve medium-b with eight parallel slots ([#1157](https://github.com/dryvist/ansible-proxmox-ai/issues/1157)) ([23ba1b3](https://github.com/dryvist/ansible-proxmox-ai/commit/23ba1b30ffc63dda4645f281069dd57430cdfabb))
* **llm_router:** add the qwen-code sandbox router key ([#1372](https://github.com/dryvist/ansible-proxmox-ai/issues/1372)) ([90414c0](https://github.com/dryvist/ansible-proxmox-ai/commit/90414c02d43eab7266e1d3324abcb492cc355a5a))
* **llm_router:** daily per-key budgets ([#1250](https://github.com/dryvist/ansible-proxmox-ai/issues/1250)) ([7963784](https://github.com/dryvist/ansible-proxmox-ai/commit/796378437af58963717d790b2c013b12d0ee18f8))
* **llm_router:** derive roster virtual keys and filter owned MCP servers in the key projection ([ed7d52a](https://github.com/dryvist/ansible-proxmox-ai/commit/ed7d52a338a6418109b0c3bd40806e82599edd87))
* **llm_router:** derive roster virtual keys and filter owned MCP servers in the key projection ([#1381](https://github.com/dryvist/ansible-proxmox-ai/issues/1381)) ([4c185f2](https://github.com/dryvist/ansible-proxmox-ai/commit/4c185f243855b73a0e5ef796d29c07a66f3d7475))
* **llm_router:** enable the hermes orchestrator router key ([#1427](https://github.com/dryvist/ansible-proxmox-ai/issues/1427)) ([88e2019](https://github.com/dryvist/ansible-proxmox-ai/commit/88e2019b0eaa2638244a6a12dcd31b1e4c5acebf))
* **llm_router:** give the CI review keys their own medium fallback tails ([473c139](https://github.com/dryvist/ansible-proxmox-ai/commit/473c13901a2056dec3661e17ad468c91582c5f2e))
* **llm_router:** give the CI review keys their own medium fallback tails ([#1389](https://github.com/dryvist/ansible-proxmox-ai/issues/1389)) ([745b267](https://github.com/dryvist/ansible-proxmox-ai/commit/745b2672e450b648975fab3a89154856257e3307))
* **llm_router:** remove the openrouter/* passthrough and register its in-use models ([#1270](https://github.com/dryvist/ansible-proxmox-ai/issues/1270)) ([5249d6a](https://github.com/dryvist/ansible-proxmox-ai/commit/5249d6ab466fec1017eb363b2a08ddd0efed3336))
* **llm-gpu-serving:** declare stress-window pause ([#1163](https://github.com/dryvist/ansible-proxmox-ai/issues/1163)) ([f213337](https://github.com/dryvist/ansible-proxmox-ai/commit/f2133374613626910a82a928a630429bf47033bc))
* **llm-gpu-serving:** set explicit prefix caching ([28283dc](https://github.com/dryvist/ansible-proxmox-ai/commit/28283dccd5e3024acd59e32ea0caa9601b22f003))
* **llm-router:** add a local-only codex-local virtual key ([#1429](https://github.com/dryvist/ansible-proxmox-ai/issues/1429)) ([b97f5fa](https://github.com/dryvist/ansible-proxmox-ai/commit/b97f5fa24dcafed14e11799331221216dc674474))
* **llm-router:** add generated target keys ([f611d32](https://github.com/dryvist/ansible-proxmox-ai/commit/f611d32b710f9c12f75c14a4e0891de53f692119))
* **llm-router:** add OpenCode Go routes, scoped target keys and explicit prefix caching ([#1426](https://github.com/dryvist/ansible-proxmox-ai/issues/1426)) ([f46f866](https://github.com/dryvist/ansible-proxmox-ai/commit/f46f86675ab5768ed97f46e9d208484487add0df))
* **llm-router:** add read-only router database preflight ([#1288](https://github.com/dryvist/ansible-proxmox-ai/issues/1288)) ([f0a5655](https://github.com/dryvist/ansible-proxmox-ai/commit/f0a56558cca2acd422e65ba901ee8c3055f8c368))
* **llm-router:** add scoped OpenCode Go routes ([1061009](https://github.com/dryvist/ansible-proxmox-ai/commit/10610090cb7cafe3f1b75c08a7946eb474408ebd))
* **llm-router:** allow only per-route client fields for the CI key ([#1303](https://github.com/dryvist/ansible-proxmox-ai/issues/1303)) ([fd6b17c](https://github.com/dryvist/ansible-proxmox-ai/commit/fd6b17c9f9267a2dd8ca7ebe5a623029844849b8))
* **llm-router:** CI-only Luna fallback for review-private ([#1286](https://github.com/dryvist/ansible-proxmox-ai/issues/1286)) ([3c35cff](https://github.com/dryvist/ansible-proxmox-ai/commit/3c35cffca467b19988f702b3d949ac56c433bbfe))
* **llm-router:** enable the docs-router-snapshot key ([#1304](https://github.com/dryvist/ansible-proxmox-ai/issues/1304)) ([0f3bad0](https://github.com/dryvist/ansible-proxmox-ai/commit/0f3bad095f2ab2906752ad9cdbefe46cce3cdba0))
* **llm-router:** enable the github-actions-oss key and its apps path ([b68dd05](https://github.com/dryvist/ansible-proxmox-ai/commit/b68dd05adfb781eeb54a364697130b9340d9f7dd))
* **llm-router:** pin the CI key to chat completions at the registry effort ([#1290](https://github.com/dryvist/ansible-proxmox-ai/issues/1290)) ([a73cde0](https://github.com/dryvist/ansible-proxmox-ai/commit/a73cde012c5c7da6fecbec5b94c97a9991b78b9b))
* **llm-router:** prioritize medium GPU primary route ([#1190](https://github.com/dryvist/ansible-proxmox-ai/issues/1190)) ([770aec8](https://github.com/dryvist/ansible-proxmox-ai/commit/770aec8c4249357a2e7bdadbe725b87ae9e2b986))
* **llm-router:** render per-token rates from the upstream price file ([#1403](https://github.com/dryvist/ansible-proxmox-ai/issues/1403)) ([012f33e](https://github.com/dryvist/ansible-proxmox-ai/commit/012f33e60e03e7eb2479faaa1db8667352226ff4))
* **llm-router:** report the price map schedule and source in the converge output ([e966545](https://github.com/dryvist/ansible-proxmox-ai/commit/e96654500b95f4a837d01f5d682c12e7979180c5))
* **llm-router:** report the price map schedule and source in the converge output ([#1430](https://github.com/dryvist/ansible-proxmox-ai/issues/1430)) ([8814705](https://github.com/dryvist/ansible-proxmox-ai/commit/881470525f1b84588cf2b0df0abe7a2ffb210f31))
* **llm-router:** resolve per-token rates from the upstream price file ([277c964](https://github.com/dryvist/ansible-proxmox-ai/commit/277c964e54e0350c91cb1cf903e766272018b894))
* **llm-router:** route model names through capability groups ([#1298](https://github.com/dryvist/ansible-proxmox-ai/issues/1298)) ([c3e5fca](https://github.com/dryvist/ansible-proxmox-ai/commit/c3e5fcae338b36e462382be1b7fb2c1127b1a917))
* **llm-router:** schedule the native price map reload ([704271b](https://github.com/dryvist/ansible-proxmox-ai/commit/704271bb91ef32a0b5f2f5e2f8382d2d9b5dddb9))
* **llm-router:** schedule the native price map reload ([#1396](https://github.com/dryvist/ansible-proxmox-ai/issues/1396)) ([8ecc671](https://github.com/dryvist/ansible-proxmox-ai/commit/8ecc67117d5590b36123aa792699efd134ef83e4))
* **llm-router:** serve local roles from the medium GPU deployment first ([#1220](https://github.com/dryvist/ansible-proxmox-ai/issues/1220)) ([87129e1](https://github.com/dryvist/ansible-proxmox-ai/commit/87129e1a9907821fe5bfc0875a384a0af771f4a7))
* **llm-router:** set llm_router_oss_ci_key_enabled to true ([#1332](https://github.com/dryvist/ansible-proxmox-ai/issues/1332)) ([178a995](https://github.com/dryvist/ansible-proxmox-ai/commit/178a995b23a1327d20e58c84566ce7c12e15b7ee))
* **llm-router:** set the Hermes key daily budget ([#1333](https://github.com/dryvist/ansible-proxmox-ai/issues/1333)) ([25758da](https://github.com/dryvist/ansible-proxmox-ai/commit/25758dadd1a6e24c36f8aee26326c4287d2feb7f))
* **llm-serving:** add GLM-5.3-Flash profile ([#1158](https://github.com/dryvist/ansible-proxmox-ai/issues/1158)) ([106671a](https://github.com/dryvist/ansible-proxmox-ai/commit/106671a62a6fbc003f2f62c7b157f881311f9e82))
* **llm-serving:** add shared 16gb GPU profile ([731d829](https://github.com/dryvist/ansible-proxmox-ai/commit/731d829b68f12a44c38a60eb1bc7adc4cf65a2db))
* **llm-serving:** add shared 16gb GPU profile ([59a953a](https://github.com/dryvist/ansible-proxmox-ai/commit/59a953a57a7a44d036ab9167a37eef9a514b8fa5))
* **llm:** enforce consumer trace and benchmark metadata ([#1160](https://github.com/dryvist/ansible-proxmox-ai/issues/1160)) ([e031c4e](https://github.com/dryvist/ansible-proxmox-ai/commit/e031c4e6691026989f026455f51926a99a92784a))
* **llm:** serve the small model from the pinned GPU guest ([#1401](https://github.com/dryvist/ansible-proxmox-ai/issues/1401)) ([79b4f9c](https://github.com/dryvist/ansible-proxmox-ai/commit/79b4f9ccf599f31a5fd12a31427a9236511cf3df))
* **model-registry:** mark superseded models old ([605b8fc](https://github.com/dryvist/ansible-proxmox-ai/commit/605b8fcba2e45747ace641f6067cf02692c78e87))
* **openbao_secrets:** add router and gateway reader domains for roster agent keys ([98a0cca](https://github.com/dryvist/ansible-proxmox-ai/commit/98a0cca3583fe193d997efc08c0e1262d9ce875f))
* **openbao_secrets:** add router and gateway reader domains for roster agent keys ([#1358](https://github.com/dryvist/ansible-proxmox-ai/issues/1358)) ([12e0c4f](https://github.com/dryvist/ansible-proxmox-ai/commit/12e0c4fb3c5b93211bbb05630f1d07e319861fde))
* **openbao_secrets:** drop owned MCP paths from legacy fetch domains ([c898d64](https://github.com/dryvist/ansible-proxmox-ai/commit/c898d64c094dd5504149a60781156c004349cbd7))
* **openbao_secrets:** drop owned MCP paths from legacy fetch domains ([#1362](https://github.com/dryvist/ansible-proxmox-ai/issues/1362)) ([c69f8a4](https://github.com/dryvist/ansible-proxmox-ai/commit/c69f8a47b002c1d45334e4e6c6a68b082cf83b95))
* **openbao_secrets:** fetch roster agent secret domains ([#1353](https://github.com/dryvist/ansible-proxmox-ai/issues/1353)) ([2cf64fa](https://github.com/dryvist/ansible-proxmox-ai/commit/2cf64fae91683657bfe1e4a12179e34c16584f1e))
* **openbao_secrets:** prune owned MCP paths from legacy fetch domains ([#1418](https://github.com/dryvist/ansible-proxmox-ai/issues/1418)) ([554ad99](https://github.com/dryvist/ansible-proxmox-ai/commit/554ad993978f331a644d12655689d85a20ba1e6a))
* prepare Stage 0 benchmark models and evaluator dispatch ([cbfccee](https://github.com/dryvist/ansible-proxmox-ai/commit/cbfccee1cc027898b271affd809715ca33d49c74))
* prepare Stage 0 benchmark models and evaluator dispatch ([a1e4386](https://github.com/dryvist/ansible-proxmox-ai/commit/a1e4386245d62d1cac37c3871b2433af4ffe339f))
* register Stage 0 model task metadata ([13dfd86](https://github.com/dryvist/ansible-proxmox-ai/commit/13dfd861fdc166d1b5cf9391a0402017d53056e9))
* **router:** enforce sensitivity-aware deployment routing ([#1170](https://github.com/dryvist/ansible-proxmox-ai/issues/1170)) ([d6f27d9](https://github.com/dryvist/ansible-proxmox-ai/commit/d6f27d9fb46e4699151d04f635d3c6e870a7a395))
* **router:** lint alias sources, seed roles only when absent, report untracked database models ([#1254](https://github.com/dryvist/ansible-proxmox-ai/issues/1254)) ([5141e3d](https://github.com/dryvist/ansible-proxmox-ai/commit/5141e3de910b3f95057d3a46f0e4c19267ddfd0d))
* **vllm:** add 262k Qwen sweep variants ([c4beb26](https://github.com/dryvist/ansible-proxmox-ai/commit/c4beb26e0c9be605358e12ffb36b2bc08f1ea375))
* **vllm:** add 262k Qwen sweep variants ([ccd9bef](https://github.com/dryvist/ansible-proxmox-ai/commit/ccd9bef6e1396944763aa6e77867dfafcb87929d))
* **vllm:** add inactive Pro 6000 sweep profiles ([#1165](https://github.com/dryvist/ansible-proxmox-ai/issues/1165)) ([989ddda](https://github.com/dryvist/ansible-proxmox-ai/commit/989dddab9a6a470b42f914b48a06cf09b83850ee))


### Bug Fixes

* **agent-prompts:** build the prompt catalog in check mode ([#1336](https://github.com/dryvist/ansible-proxmox-ai/issues/1336)) ([eea71d3](https://github.com/dryvist/ansible-proxmox-ai/commit/eea71d3a10b1f4184dad5a4ef332f7c9e4c26dad))
* **agentgateway_docker:** request the embed capability name for docs search ([d894ff7](https://github.com/dryvist/ansible-proxmox-ai/commit/d894ff70960b568fbdd26e5cee813aa369bbe47b))
* **agentgateway_docker:** request the embed capability name for docs search ([#1388](https://github.com/dryvist/ansible-proxmox-ai/issues/1388)) ([f238590](https://github.com/dryvist/ansible-proxmox-ai/commit/f2385902600fe06caacf13144c46d52d54ebfe96))
* **ai-runner:** keep the success push disabled when the ntfy topic is empty ([dd24d02](https://github.com/dryvist/ansible-proxmox-ai/commit/dd24d028452e6cb8bda0c6e7c591bf234dc8a79b))
* **ai-runner:** route successes to status topic ([eccb11d](https://github.com/dryvist/ansible-proxmox-ai/commit/eccb11d522650b80e466524528780a0583948d4e))
* align event router aliases with OpenBao paths ([3031e2b](https://github.com/dryvist/ansible-proxmox-ai/commit/3031e2b476236b02fd67ab33df79aac2f2cd774b))
* align seed coverage and campaign dimensions ([de4b740](https://github.com/dryvist/ansible-proxmox-ai/commit/de4b74044b9e5c5c9a24f1395272aabb4e22208d))
* **ansible:** skip NVIDIA package installs in check mode before repository write ([#1433](https://github.com/dryvist/ansible-proxmox-ai/issues/1433)) ([872d810](https://github.com/dryvist/ansible-proxmox-ai/commit/872d810fddaaa5789e08f62b9e01a843230db339))
* **benchmarks:** record enforced runtime GPU limit ([#1179](https://github.com/dryvist/ansible-proxmox-ai/issues/1179)) ([078dd29](https://github.com/dryvist/ansible-proxmox-ai/commit/078dd29512340f9d84e36fff4470c04182534533))
* **campaign:** keep dimensions within converter schema ([3324657](https://github.com/dryvist/ansible-proxmox-ai/commit/3324657d427437ac603e75f58129ce5089594740))
* **campaign:** report missing uv preflight binary ([#1174](https://github.com/dryvist/ansible-proxmox-ai/issues/1174)) ([0826b1e](https://github.com/dryvist/ansible-proxmox-ai/commit/0826b1e6ba4a869bc6ec92e90ed49a791f286c0a))
* **ci:** balance router contract batches ([#1210](https://github.com/dryvist/ansible-proxmox-ai/issues/1210)) ([da2f6a8](https://github.com/dryvist/ansible-proxmox-ai/commit/da2f6a837b178b0a80a58f3a0618fbb4bd9b883f))
* **ci:** condense global inventory comments ([#1211](https://github.com/dryvist/ansible-proxmox-ai/issues/1211)) ([adef752](https://github.com/dryvist/ansible-proxmox-ai/commit/adef752005a04dcfb25c03266cc3c75e124abd42))
* **ci:** cover contract inputs and full promotion suites ([#1201](https://github.com/dryvist/ansible-proxmox-ai/issues/1201)) ([e05bb58](https://github.com/dryvist/ansible-proxmox-ai/commit/e05bb58232c6a98bb3f9c799941eb1f5d7fba4f6))
* **ci:** declare router contract coverage ([ee76250](https://github.com/dryvist/ansible-proxmox-ai/commit/ee762502cfa9d63009bc72f47f5960911557b1d4))
* **ci:** declare router contract coverage ([cbf1a4f](https://github.com/dryvist/ansible-proxmox-ai/commit/cbf1a4f2c31d7f1311befbfa483d22161b7a6caa))
* **ci:** ensure cached Ansible requirements are complete ([3ddc00a](https://github.com/dryvist/ansible-proxmox-ai/commit/3ddc00a33329e98d124c2ed74a221a303067fc97))
* **ci:** give the data contract job the 15-minute pull request cap ([#1318](https://github.com/dryvist/ansible-proxmox-ai/issues/1318)) ([7610272](https://github.com/dryvist/ansible-proxmox-ai/commit/7610272dacfd1aff43e3128a73b00dcd3e6e08a2))
* **ci:** group isolated router contract playbooks ([#1200](https://github.com/dryvist/ansible-proxmox-ai/issues/1200)) ([a8425e3](https://github.com/dryvist/ansible-proxmox-ai/commit/a8425e3ca49e8620de85ef41389b9f8a4483fa18))
* **ci:** install Galaxy requirements on cache miss ([3f0f0fb](https://github.com/dryvist/ansible-proxmox-ai/commit/3f0f0fbbcf13c4e249b5f6fd1781f17ada958707))
* **ci:** pack the Router contract shards by measured minutes ([#1393](https://github.com/dryvist/ansible-proxmox-ai/issues/1393)) ([c7db173](https://github.com/dryvist/ansible-proxmox-ai/commit/c7db173323608677294c1a9257951d1a44953122))
* **ci:** park Stage 0 router candidates ([#1188](https://github.com/dryvist/ansible-proxmox-ai/issues/1188)) ([52463c6](https://github.com/dryvist/ansible-proxmox-ai/commit/52463c6dbe0ae474fd0a9dcdc158addb78049cc6))
* **ci:** preserve router contract manifest order ([c7ee61d](https://github.com/dryvist/ansible-proxmox-ai/commit/c7ee61d85524bdbbc40fa4abb95c1a8f214b1104))
* **ci:** preserve router contract manifest order ([d429422](https://github.com/dryvist/ansible-proxmox-ai/commit/d4294226f0c46de4170a4add62335d3fd47287e0))
* **ci:** refresh pinned Galaxy cache namespace ([1a478d7](https://github.com/dryvist/ansible-proxmox-ai/commit/1a478d73c18445f28c859b37a5b4278a53df1417))
* **ci:** refresh shared workflow pin and scenario filters ([306e343](https://github.com/dryvist/ansible-proxmox-ai/commit/306e343351f7dff8f738c57a58210b0f29bb22f3))
* **ci:** register Hermes contract caller paths ([#1202](https://github.com/dryvist/ansible-proxmox-ai/issues/1202)) ([0fa938a](https://github.com/dryvist/ansible-proxmox-ai/commit/0fa938aeb3dcd200f8eaa04fe121aaedb7c5aa44))
* **ci:** repair GPU contract cache and admission checks ([31d5bf9](https://github.com/dryvist/ansible-proxmox-ai/commit/31d5bf92c98bdfe30fe9715c9619bc9fd39019e1))
* **ci:** run data contracts alongside full CI ([#1206](https://github.com/dryvist/ansible-proxmox-ai/issues/1206)) ([a98f2b9](https://github.com/dryvist/ansible-proxmox-ai/commit/a98f2b972c7cea1ac8e35c13bfb0b562812b4e7a))
* **ci:** run only affected data contracts and keep each chunk under the 15-minute cap ([#1378](https://github.com/dryvist/ansible-proxmox-ai/issues/1378)) ([012179a](https://github.com/dryvist/ansible-proxmox-ai/commit/012179ab8a94067ddc14619dfcdbad9671e1385e))
* **ci:** run router matrix on matrix workflow edits ([#1212](https://github.com/dryvist/ansible-proxmox-ai/issues/1212)) ([7938d40](https://github.com/dryvist/ansible-proxmox-ai/commit/7938d40263a9a9b8d073d450dab716c93213e202))
* **ci:** run the full Molecule lifecycle ([#1198](https://github.com/dryvist/ansible-proxmox-ai/issues/1198)) ([04a114b](https://github.com/dryvist/ansible-proxmox-ai/commit/04a114b43f7e73262e6bf91b788f75a841a6c1fc))
* **ci:** schedule router contracts as independent jobs ([5dfc0b6](https://github.com/dryvist/ansible-proxmox-ai/commit/5dfc0b69ee13095204aa5749c54f0b78504a897b))
* **ci:** schedule router contracts as independent jobs ([d71c134](https://github.com/dryvist/ansible-proxmox-ai/commit/d71c1344e6213acd9f2b5ea37f1d3df6b1466ca9))
* **ci:** scope contract checks, fail closed to the full suite, and bound shard time ([#1231](https://github.com/dryvist/ansible-proxmox-ai/issues/1231)) ([36c7860](https://github.com/dryvist/ansible-proxmox-ai/commit/36c78604a5aa192ce9017c1307e72706e4677f86))
* **ci:** scope model campaign Molecule coverage ([#1181](https://github.com/dryvist/ansible-proxmox-ai/issues/1181)) ([6b06289](https://github.com/dryvist/ansible-proxmox-ai/commit/6b0628956f4d8beeb5f154db064dbabd191b3a15))
* **ci:** select focused contract coverage ([#1196](https://github.com/dryvist/ansible-proxmox-ai/issues/1196)) ([93da583](https://github.com/dryvist/ansible-proxmox-ai/commit/93da5836f4504ad93ded982bee96b8c868d54a0f))
* **ci:** size the Molecule job timeout from the slowest scenario ([#1301](https://github.com/dryvist/ansible-proxmox-ai/issues/1301)) ([b039278](https://github.com/dryvist/ansible-proxmox-ai/commit/b03927818790621557f3b1be4b6eba3920b59aed))
* **ci:** skip release-please manifest in contract scope selection ([#1246](https://github.com/dryvist/ansible-proxmox-ai/issues/1246)) ([359c09e](https://github.com/dryvist/ansible-proxmox-ai/commit/359c09e59fef4310533c2fa2945e59856d899c78))
* **ci:** use checked-out installer blob for updates ([d927974](https://github.com/dryvist/ansible-proxmox-ai/commit/d927974a700a42146221a98b0eba8a98813aae6e))
* **ci:** use native nested Docker setup ([55f7e61](https://github.com/dryvist/ansible-proxmox-ai/commit/55f7e61f2594ff19adf9408dd718540f3ec56c92))
* **ci:** use native nested Docker setup ([53c33ae](https://github.com/dryvist/ansible-proxmox-ai/commit/53c33ae949954ab9bc427d3ae0d977cce2e7afd6))
* **ci:** verify Galaxy dependencies after cache restore ([2eefb87](https://github.com/dryvist/ansible-proxmox-ai/commit/2eefb87a0dccfc067195a049a5d1d38e85cb137a))
* **ci:** verify restored Galaxy dependencies ([1854f41](https://github.com/dryvist/ansible-proxmox-ai/commit/1854f4159a33e09d3605e788cb4e784b29b55611))
* **ci:** verify restored Galaxy dependencies ([f380e25](https://github.com/dryvist/ansible-proxmox-ai/commit/f380e25852ec68565e93b90639491b31d21434de))
* **clickhouse_docker:** mount users.d writable and owned by the container user ([7e17a1b](https://github.com/dryvist/ansible-proxmox-ai/commit/7e17a1b747acd25ed19f0ed18ccf715445405008))
* **clickhouse_docker:** mount users.d writable and owned by the container user ([#1437](https://github.com/dryvist/ansible-proxmox-ai/issues/1437)) ([759926e](https://github.com/dryvist/ansible-proxmox-ai/commit/759926e9947f782385212ee3e02bee02bb9787b2))
* **clickhouse_docker:** name the environment in the missing-password messages ([3c070ed](https://github.com/dryvist/ansible-proxmox-ai/commit/3c070ed06c044edfb631ad75635e3a72f0dbb53f))
* **clickhouse_docker:** read the metrics port from the published constant ([d20bc14](https://github.com/dryvist/ansible-proxmox-ai/commit/d20bc144c9c59cceaabe47a98a20821741771603))
* **clickhouse_docker:** read the metrics port from the published constant ([#1394](https://github.com/dryvist/ansible-proxmox-ai/issues/1394)) ([ebdb810](https://github.com/dryvist/ansible-proxmox-ai/commit/ebdb810d20e3773455967a40a0976b054d42eaef))
* declare local agent key fetch gates ([a7291df](https://github.com/dryvist/ansible-proxmox-ai/commit/a7291df5bd0c122618c358148e626c0235f5586d))
* **fabric_watchdog:** use unauthenticated LiteLLM liveness ([575d8f2](https://github.com/dryvist/ansible-proxmox-ai/commit/575d8f2bda0781658bf4b41c61d3aa3363d880fb))
* **fabric_watchdog:** use unauthenticated LiteLLM liveness ([8cf115b](https://github.com/dryvist/ansible-proxmox-ai/commit/8cf115b6d18f1c7fb8833b84849f216832ffa42d))
* **gpu-serving:** assert GPU-group membership and guard cache paths ([#1230](https://github.com/dryvist/ansible-proxmox-ai/issues/1230)) ([5cf6edc](https://github.com/dryvist/ansible-proxmox-ai/commit/5cf6edc6adb4d07bfc07c7355156b2b80c7fe3eb))
* **gpu:** downgrade every installed NVIDIA driver package in one transaction ([#1317](https://github.com/dryvist/ansible-proxmox-ai/issues/1317)) ([1e91492](https://github.com/dryvist/ansible-proxmox-ai/commit/1e914929b5de72b829d5941b0f4eced0516fb3ac))
* **gpu:** install NVIDIA userspace at the host module version ([#1315](https://github.com/dryvist/ansible-proxmox-ai/issues/1315)) ([aa4cca0](https://github.com/dryvist/ansible-proxmox-ai/commit/aa4cca0d58ac52df844e5434607e0c8753385e24))
* **gpu:** validate benchmark-only artifacts against target output ([0cd17b4](https://github.com/dryvist/ansible-proxmox-ai/commit/0cd17b496980e29ae38691b3c0f249cffd30fcd8))
* **hermes_agent:** copy only bundle skills from the nix-hermes bundle ([#1431](https://github.com/dryvist/ansible-proxmox-ai/issues/1431)) ([b3d3d5a](https://github.com/dryvist/ansible-proxmox-ai/commit/b3d3d5a65cd2d2bbc83ab7a1b5f98fa061328bc7))
* **hermes_agent:** default agentic crons to the inventory cron model ([#1339](https://github.com/dryvist/ansible-proxmox-ai/issues/1339)) ([9edc078](https://github.com/dryvist/ansible-proxmox-ai/commit/9edc0785b935440413122117822af547bdcbbf09))
* **hermes_agent:** reject empty router keys before rendering secrets ([9de89c0](https://github.com/dryvist/ansible-proxmox-ai/commit/9de89c0f45d251d890989d4907dbea04a39e4ea4))
* **hermes_agent:** require mounted roster homes ([542746e](https://github.com/dryvist/ansible-proxmox-ai/commit/542746e281efeb1a929df5e0177cdc7994cc9f53))
* **hermes_agent:** resolve the Codex auth view from the inventory identity ([#1252](https://github.com/dryvist/ansible-proxmox-ai/issues/1252)) ([9384c73](https://github.com/dryvist/ansible-proxmox-ai/commit/9384c73d12eee1a53644b69204b0a5f0d6147897))
* **hermes_agent:** rollup separates provider-cap and stale cron failures ([#1248](https://github.com/dryvist/ansible-proxmox-ai/issues/1248)) ([f7b1358](https://github.com/dryvist/ansible-proxmox-ai/commit/f7b1358d97d60debe952a75a105f01af091bfa8d))
* **hermes_agent:** run read-only probes in check mode ([#1337](https://github.com/dryvist/ansible-proxmox-ai/issues/1337)) ([a4f5b03](https://github.com/dryvist/ansible-proxmox-ai/commit/a4f5b03d5770526ebbe979807335e36b16ef0624))
* **hermes-agent:** build the prompt catalog in check mode ([eea71d3](https://github.com/dryvist/ansible-proxmox-ai/commit/eea71d3a10b1f4184dad5a4ef332f7c9e4c26dad))
* **hermes:** log the cause of every brain-probe DOWN ([#1216](https://github.com/dryvist/ansible-proxmox-ai/issues/1216)) ([d7b646e](https://github.com/dryvist/ansible-proxmox-ai/commit/d7b646ea3603cf7486ae2ddd6f540b49137918bd))
* **hermes:** render service pulse baseline from configuration ([#1204](https://github.com/dryvist/ansible-proxmox-ai/issues/1204)) ([23f8677](https://github.com/dryvist/ansible-proxmox-ai/commit/23f8677edeadaa11eb0bcf8ae99dc2fe2a15183d))
* **hermes:** restore the bundle pin and load the fabric registry ([#1331](https://github.com/dryvist/ansible-proxmox-ai/issues/1331)) ([3490f9c](https://github.com/dryvist/ansible-proxmox-ai/commit/3490f9c4c0f0526487393db5d2dbf42c52217fa9))
* **hermes:** run bot-pr-triage hourly to keep the cron pool timeout ([c25c2c5](https://github.com/dryvist/ansible-proxmox-ai/commit/c25c2c510547b11197285e72d1b7d102d3c9ecb1))
* **hindsight_docker:** switch model thinking off for Hindsight LLM requests ([57fe6c6](https://github.com/dryvist/ansible-proxmox-ai/commit/57fe6c6fe87eafeecf77710ba3dd53a578d2fecb))
* **hindsight_docker:** switch model thinking off for Hindsight LLM requests ([#1402](https://github.com/dryvist/ansible-proxmox-ai/issues/1402)) ([ed37593](https://github.com/dryvist/ansible-proxmox-ai/commit/ed3759351d1b3e28079a76c644bdb09089e4bae6))
* **hindsight-bank-dr:** run the OpenBao login, read and revoke in check mode ([66dcde8](https://github.com/dryvist/ansible-proxmox-ai/commit/66dcde811e18c7b997f357f06eabc9b207da2e8d))
* **hindsight-bank-dr:** run the OpenBao login, read and revoke in check mode ([#1334](https://github.com/dryvist/ansible-proxmox-ai/issues/1334)) ([74a399f](https://github.com/dryvist/ansible-proxmox-ai/commit/74a399f576c362f7f3d7a3ed621b2d70f1d30aed))
* **hindsight:** tune retain extraction limits ([#1203](https://github.com/dryvist/ansible-proxmox-ai/issues/1203)) ([90340ce](https://github.com/dryvist/ansible-proxmox-ai/commit/90340cea57474e6aa97b8141baa1adcbca0ec5ed))
* include event keys in ZDR contract ([696dc4d](https://github.com/dryvist/ansible-proxmox-ai/commit/696dc4d5869904696fd612ab27b3e4b7ac882623))
* **inventory:** keep GPU profile var in all.yml ([#1207](https://github.com/dryvist/ansible-proxmox-ai/issues/1207)) ([4ea187e](https://github.com/dryvist/ansible-proxmox-ai/commit/4ea187edb62edeab28cb74c8b8f0c251cd9c0764))
* **inventory:** keep GPU serving frozen on the light-tier GPU host ([cde57a5](https://github.com/dryvist/ansible-proxmox-ai/commit/cde57a547039ea3522b4cbfab26328ea516fdfa2))
* **inventory:** set llama_cpp_service_enabled false in one host_vars file ([#1439](https://github.com/dryvist/ansible-proxmox-ai/issues/1439)) ([cde57a5](https://github.com/dryvist/ansible-proxmox-ai/commit/cde57a547039ea3522b4cbfab26328ea516fdfa2))
* keep Stage 0 registry within token limits ([320c9cd](https://github.com/dryvist/ansible-proxmox-ai/commit/320c9cd99b8ed88d9902ebc26d06629a5d83b4de))
* keep Stage 0 registry within token limits ([53cf3f5](https://github.com/dryvist/ansible-proxmox-ai/commit/53cf3f51a1fe7ab3a997668dac561ff388da04a1))
* **langflow_docker:** disable gunicorn preload so workers keep superuser credentials ([93654a8](https://github.com/dryvist/ansible-proxmox-ai/commit/93654a8673b3e9146d0b09a68461760e7ca36a04))
* **langflow_docker:** set gunicorn preload to false ([946dce2](https://github.com/dryvist/ansible-proxmox-ai/commit/946dce2d7de27d07f4026f3881643f81074b9ea6))
* **langfuse_docker:** score incomplete decisions faithfully ([bc1562c](https://github.com/dryvist/ansible-proxmox-ai/commit/bc1562c3a6171d72223064382ffc65ec2be1bd5d))
* **langfuse:** declare text_log once so its TTL applies ([#1262](https://github.com/dryvist/ansible-proxmox-ai/issues/1262)) ([9b7dd44](https://github.com/dryvist/ansible-proxmox-ai/commit/9b7dd4415bce9413c75f896837a8271f0e36fd76))
* **langfuse:** gate the code-eval dispatcher and normalize Brier predictions ([#1228](https://github.com/dryvist/ansible-proxmox-ai/issues/1228)) ([ea98832](https://github.com/dryvist/ansible-proxmox-ai/commit/ea988323eff4300c60206cf6cb9ba1c2f696d9b9))
* **langfuse:** log ClickHouse at information and expire its system logs ([#1257](https://github.com/dryvist/ansible-proxmox-ai/issues/1257)) ([a50a09d](https://github.com/dryvist/ansible-proxmox-ai/commit/a50a09d20a6c636961db9b22d015d192b13974c1))
* **langfuse:** retry the router connection upsert after a restart ([#1268](https://github.com/dryvist/ansible-proxmox-ai/issues/1268)) ([4665470](https://github.com/dryvist/ansible-proxmox-ai/commit/46654709a149cf58d4c26795e9961f6f3475c302))
* **langfuse:** skip the per-event ClickHouse read during ingestion ([#1256](https://github.com/dryvist/ansible-proxmox-ai/issues/1256)) ([1ea8c03](https://github.com/dryvist/ansible-proxmox-ai/commit/1ea8c0391b0e824e6cad22604470534a10f7601a))
* **llama_cpp:** skip release install consumers in check mode ([#1349](https://github.com/dryvist/ansible-proxmox-ai/issues/1349)) ([6313eca](https://github.com/dryvist/ansible-proxmox-ai/commit/6313eca01a29592e5aa206c92d0a68abf9155ade))
* **llama-cpp:** stop managing ownership of the read-only models mount ([#1309](https://github.com/dryvist/ansible-proxmox-ai/issues/1309)) ([b9b140d](https://github.com/dryvist/ansible-proxmox-ai/commit/b9b140d4328681dd6a179d3e7d8a35469a60879f))
* **llama.cpp:** pin release assets and proxy artifact downloads ([#1167](https://github.com/dryvist/ansible-proxmox-ai/issues/1167)) ([64fa290](https://github.com/dryvist/ansible-proxmox-ai/commit/64fa290bdba386867f848dc1b0c06d9140d50d0b))
* **llamacpp-release:** retry the pinned release asset download ([#1321](https://github.com/dryvist/ansible-proxmox-ai/issues/1321)) ([df9ca27](https://github.com/dryvist/ansible-proxmox-ai/commit/df9ca27a2029c9eb4516c2aff86d3e0079bb385e))
* **llm_gpu_serving:** install a C compiler for Triton's runtime build ([#1155](https://github.com/dryvist/ansible-proxmox-ai/issues/1155)) ([6ff7339](https://github.com/dryvist/ansible-proxmox-ai/commit/6ff7339a5b35aa06a90b4da24593de46c34bf7e8))
* **llm_gpu_serving:** install FlashInfer kernels and CUDA toolkit ([#1156](https://github.com/dryvist/ansible-proxmox-ai/issues/1156)) ([778d21a](https://github.com/dryvist/ansible-proxmox-ai/commit/778d21ab136d6a51ae675108cc8e03ccd8e355ef))
* **llm_gpu_serving:** let a profile switch clear its own server before downloading ([714b623](https://github.com/dryvist/ansible-proxmox-ai/commit/714b623a93c387717571764e504ef4bf04dc2936))
* **llm_gpu_serving:** refresh CUDA apt cache after repo changes ([#1432](https://github.com/dryvist/ansible-proxmox-ai/issues/1432)) ([c472c25](https://github.com/dryvist/ansible-proxmox-ai/commit/c472c25969b754f96427a9852db4d957e7508f48))
* **llm_router:** accept capability names in preflight checks ([#1346](https://github.com/dryvist/ansible-proxmox-ai/issues/1346)) ([b29ce89](https://github.com/dryvist/ansible-proxmox-ai/commit/b29ce89ebb74607e670dbc4cb9a0018060574b74))
* **llm_router:** alias small to the primary capability while it has no member ([#1369](https://github.com/dryvist/ansible-proxmox-ai/issues/1369)) ([1b3f5e5](https://github.com/dryvist/ansible-proxmox-ai/commit/1b3f5e57fbb3b854910d606a35a96259aea3896a))
* **llm_router:** apply CI thinking-off defaults to the medium capability ([e69c47a](https://github.com/dryvist/ansible-proxmox-ai/commit/e69c47ae0fdcde956fdabff325d01be815321221))
* **llm_router:** apply CI thinking-off defaults to the medium capability ([#1376](https://github.com/dryvist/ansible-proxmox-ai/issues/1376)) ([1af2c8e](https://github.com/dryvist/ansible-proxmox-ai/commit/1af2c8e519e7ddb9cdbc9695658bd995ac1ded5a))
* **llm_router:** attribute untraced keys instead of rejecting them ([#1235](https://github.com/dryvist/ansible-proxmox-ai/issues/1235)) ([44e33bd](https://github.com/dryvist/ansible-proxmox-ai/commit/44e33bd332282d317bdfd557cfad6a9bf8c053c7))
* **llm_router:** hand router hosts only the Hermes profile names ([b3efd98](https://github.com/dryvist/ansible-proxmox-ai/commit/b3efd98a7ae58587cce94ff5658c14b7affac7df))
* **llm_router:** hand router hosts only the Hermes profile names ([#1406](https://github.com/dryvist/ansible-proxmox-ai/issues/1406)) ([1a3d2cb](https://github.com/dryvist/ansible-proxmox-ai/commit/1a3d2cb7470c0e1d2eb56f454482a15f669cb4c4))
* **llm_router:** keep cache_control when merging system content ([#1351](https://github.com/dryvist/ansible-proxmox-ai/issues/1351)) ([52b0456](https://github.com/dryvist/ansible-proxmox-ai/commit/52b0456c01de0a81ec2b005644238e7fa211f216))
* **llm_router:** keep local keys on capability names ([#1350](https://github.com/dryvist/ansible-proxmox-ai/issues/1350)) ([7550b2f](https://github.com/dryvist/ansible-proxmox-ai/commit/7550b2fde37c151578b8ee580265bbb44c239138))
* **llm_router:** merge Anthropic system content in the deployment hook ([#1347](https://github.com/dryvist/ansible-proxmox-ai/issues/1347)) ([f5afff5](https://github.com/dryvist/ansible-proxmox-ai/commit/f5afff5ec69bcc024c26af4d30e269612bb8a912))
* **llm_router:** order route-group members by input price ([74a0daf](https://github.com/dryvist/ansible-proxmox-ai/commit/74a0daffaaaa6ccfc02587e367146560b86f9d6e))
* **llm_router:** order route-group members by input price ([#1387](https://github.com/dryvist/ansible-proxmox-ai/issues/1387)) ([c731146](https://github.com/dryvist/ansible-proxmox-ai/commit/c73114644dbb826a3c115168a3a93e5f6c1a8b9e))
* **llm_router:** read UI settings values by key in drift check ([be37eaf](https://github.com/dryvist/ansible-proxmox-ai/commit/be37eaf7989cc106f497aefd0525be690c92469b))
* **llm-model-campaign:** run controller-side tasks without privilege escalation ([#1149](https://github.com/dryvist/ansible-proxmox-ai/issues/1149)) ([f96d592](https://github.com/dryvist/ansible-proxmox-ai/commit/f96d5923dffaa72c78be37de39569f9d3e3bfc42))
* **llm-router:** align ZDR regression contracts ([9dd4913](https://github.com/dryvist/ansible-proxmox-ai/commit/9dd491379e33b4891fd3e50001ea5965c4793967))
* **llm-router:** compare key budget windows and object permissions by declared fields ([#1153](https://github.com/dryvist/ansible-proxmox-ai/issues/1153)) ([82f1229](https://github.com/dryvist/ansible-proxmox-ai/commit/82f122936f25d0ba60cc5e587b7d5d7c431951aa))
* **llm-router:** compare the gate by physical id and resolve the large and brain capabilities ([#1335](https://github.com/dryvist/ansible-proxmox-ai/issues/1335)) ([2248ee9](https://github.com/dryvist/ansible-proxmox-ai/commit/2248ee97ea00990f47d8723b7f66f09c1a60beb5))
* **llm-router:** count the gpu tier as estate in the egress assert ([#1222](https://github.com/dryvist/ansible-proxmox-ai/issues/1222)) ([f4484d7](https://github.com/dryvist/ansible-proxmox-ai/commit/f4484d78c9181082588e97b120f9d8b4e62d14a6))
* **llm-router:** default thinking off for CI key chat calls to review roles ([1224d42](https://github.com/dryvist/ansible-proxmox-ai/commit/1224d42067f34bda991c3155ee82547aa7533964))
* **llm-router:** default thinking off for CI key chat calls to review roles ([#1320](https://github.com/dryvist/ansible-proxmox-ai/issues/1320)) ([2ad6a4e](https://github.com/dryvist/ansible-proxmox-ai/commit/2ad6a4ecbf9c9a10f22cc5e5fbf4438e62ea239b))
* **llm-router:** default thinking off for the github-actions-oss-interim key ([#1330](https://github.com/dryvist/ansible-proxmox-ai/issues/1330)) ([9efb4a1](https://github.com/dryvist/ansible-proxmox-ai/commit/9efb4a1bd54a7986024f9603c9880ba666eb35fe))
* **llm-router:** deploy the exfiltration matcher into the bundled category folder ([#1398](https://github.com/dryvist/ansible-proxmox-ai/issues/1398)) ([42238fb](https://github.com/dryvist/ansible-proxmox-ai/commit/42238fb3c91e6a98601bd06ef5f2397c6ca3adb8))
* **llm-router:** derive serving endpoint from inventory ([0539ec1](https://github.com/dryvist/ansible-proxmox-ai/commit/0539ec13b2ed55f5c23abe4d54765b63a5be39e4))
* **llm-router:** derive serving endpoint from inventory ([dc23e00](https://github.com/dryvist/ansible-proxmox-ai/commit/dc23e001b05a63d985cbef8bf848331ba57cd8fb))
* **llm-router:** drop the push-created Lens tables ahead of the LiteLLM rename migration ([#1425](https://github.com/dryvist/ansible-proxmox-ai/issues/1425)) ([6be91f6](https://github.com/dryvist/ansible-proxmox-ai/commit/6be91f6f2d5dec4a7a12018d55c143aa86559b52))
* **llm-router:** fall back from an unrendered small capability ([#1338](https://github.com/dryvist/ansible-proxmox-ai/issues/1338)) ([d7f4c14](https://github.com/dryvist/ansible-proxmox-ai/commit/d7f4c1408eaaf204d14974b683b6a47a034d674e))
* **llm-router:** group drift notifications by file ([77a4767](https://github.com/dryvist/ansible-proxmox-ai/commit/77a4767bdf9f566e4a2fa22dbbe59dc603e31cfa))
* **llm-router:** group drift notifications by file and route job successes to status ([#1385](https://github.com/dryvist/ansible-proxmox-ai/issues/1385)) ([2a6f5ff](https://github.com/dryvist/ansible-proxmox-ai/commit/2a6f5ffd4912f16ae21e04d1a3a4d1c7455a7b06))
* **llm-router:** keep one configured auto-router ([6808a2f](https://github.com/dryvist/ansible-proxmox-ai/commit/6808a2f3634a58b2952d0def2edbe18911f3ac8b))
* **llm-router:** keep one configured auto-router ([afb9d61](https://github.com/dryvist/ansible-proxmox-ai/commit/afb9d615379d96c5418f66ceaa247ca4d528ef96))
* **llm-router:** load scope inputs for generated inventory ([dd071d5](https://github.com/dryvist/ansible-proxmox-ai/commit/dd071d5a51c3a964c8dfb6105ddbb5143ef14b88))
* **llm-router:** load scope inputs for generated inventory ([0346dfb](https://github.com/dryvist/ansible-proxmox-ai/commit/0346dfb1df3cb37c42673dafe1b11112524d91ce))
* **llm-router:** override the become variable on the controller price-map block ([#1423](https://github.com/dryvist/ansible-proxmox-ai/issues/1423)) ([57da68b](https://github.com/dryvist/ansible-proxmox-ai/commit/57da68baf4f47de79a9a1f31b0a8c4e73116ba6d))
* **llm-router:** park mapped server swap models ([1f8ca18](https://github.com/dryvist/ansible-proxmox-ai/commit/1f8ca1811513aebd74994afa2227951d14c18692))
* **llm-router:** pin prisma to 0.11.0 for litellm 1.104.0 ([c95c61d](https://github.com/dryvist/ansible-proxmox-ai/commit/c95c61de2a3f3f0bbfa6c8ecca775a8c96208b23))
* **llm-router:** pin prisma to 0.11.0 for litellm 1.104.0 ([532db17](https://github.com/dryvist/ansible-proxmox-ai/commit/532db1758ae9f65f3bfdb113f83b4eaa132e72c2))
* **llm-router:** preserve medium-a admission limit ([ac80d6a](https://github.com/dryvist/ansible-proxmox-ai/commit/ac80d6aed7706709d7057e4f71b2df4163d1475d))
* **llm-router:** reconcile role tags only on database-backed deployments ([#1241](https://github.com/dryvist/ansible-proxmox-ai/issues/1241)) ([840cb16](https://github.com/dryvist/ansible-proxmox-ai/commit/840cb160c5b10a2573adf7baf7aceaecc3bfa15e))
* **llm-router:** reconcile seeded key policy and alert routing ([761cae4](https://github.com/dryvist/ansible-proxmox-ai/commit/761cae4fbc91dacd95344ac934b4382d25f213bd))
* **llm-router:** reinstall prisma when a stale generated client breaks import ([#1227](https://github.com/dryvist/ansible-proxmox-ai/issues/1227)) ([624e588](https://github.com/dryvist/ansible-proxmox-ai/commit/624e588798147cb1e447c580201ee46cdb36eb5c))
* **llm-router:** remove header-set retry and timeout values for the CI key ([#1305](https://github.com/dryvist/ansible-proxmox-ai/issues/1305)) ([e5d4ed9](https://github.com/dryvist/ansible-proxmox-ai/commit/e5d4ed900ccdcf31db93a92f23f94d7d013fe36c))
* **llm-router:** run the controller price-map fetch without privilege escalation ([0b080b6](https://github.com/dryvist/ansible-proxmox-ai/commit/0b080b69d7a146ed88dfc0cfed87c2879e8ebacc))
* **llm-router:** run the controller price-map fetch without privilege escalation ([#1413](https://github.com/dryvist/ansible-proxmox-ai/issues/1413)) ([ad29a71](https://github.com/dryvist/ansible-proxmox-ai/commit/ad29a719b7f241c74a035060b32c0c99e2fb62d5))
* **llm-router:** scope role-map contract ([bcb774c](https://github.com/dryvist/ansible-proxmox-ai/commit/bcb774c6f1a941ab9b42218f535eb7de72f1fa3d))
* **llm-router:** send each Hermes agent the bearer for its identity ([#1234](https://github.com/dryvist/ansible-proxmox-ai/issues/1234)) ([03d70a6](https://github.com/dryvist/ansible-proxmox-ai/commit/03d70a6c81f6d1a9a7aaa82365753eb94a5fbe9b))
* **llm-router:** set the thinking default as a top-level chat_template_kwargs ([0251043](https://github.com/dryvist/ansible-proxmox-ai/commit/02510438ec3a8488677cfe73e6a8c600988ecd07))
* **llm-router:** tolerate incomplete rendered rows ([11cfe75](https://github.com/dryvist/ansible-proxmox-ai/commit/11cfe754326a429efc37140a12e56067a0466719))
* **llm-router:** use shared ZDR consumer classes ([e239ed2](https://github.com/dryvist/ansible-proxmox-ai/commit/e239ed2efb1dddcb6e908019d66ed97096e8cd95))
* **llm-router:** wait past the Prisma toolchain timeout for liveness ([#1311](https://github.com/dryvist/ansible-proxmox-ai/issues/1311)) ([72a2538](https://github.com/dryvist/ansible-proxmox-ai/commit/72a253838510b217f453801fc60d5ae3ba9cc39a))
* **llm-serving:** derive model-store profile validation from registry ([5e89879](https://github.com/dryvist/ansible-proxmox-ai/commit/5e8987953e6a328dd1e9b0c15af0b4823a657d1c))
* **model-registry:** keep the primary model enabled ([a9e331a](https://github.com/dryvist/ansible-proxmox-ai/commit/a9e331acb0780cb596a434418f482fa8f0385697))
* **model-registry:** restore hermes-cloud-openrouter routes the contract requires ([4631477](https://github.com/dryvist/ansible-proxmox-ai/commit/4631477da40d8cd61d909525a44b03a8207eaee5))
* **model-registry:** retain unproven successors ([6b9b3cb](https://github.com/dryvist/ansible-proxmox-ai/commit/6b9b3cb9eef7e7b6020aa347a1bb02ee8761d394))
* **model-registry:** retire superseded cloud aliases ([dc62dbf](https://github.com/dryvist/ansible-proxmox-ai/commit/dc62dbfbf87d8f16328bce4d200898461c701a2c))
* **model-registry:** retire superseded models ([42427fa](https://github.com/dryvist/ansible-proxmox-ai/commit/42427faf9316301654b618eb7af70da595be5bad))
* **model-registry:** route hermes-cloud-openrouter to current-generation models ([b1418a6](https://github.com/dryvist/ansible-proxmox-ai/commit/b1418a6219625bf103159d3d0e9b904d724ccb36))
* **model-registry:** trim Qwen facts below token limit ([da95c29](https://github.com/dryvist/ansible-proxmox-ai/commit/da95c29bae3fc98aae6999e359e34a3682b1e410))
* **model-store:** derive seed profile coverage from registry ([9468f75](https://github.com/dryvist/ansible-proxmox-ai/commit/9468f75ab5ac62aa0288e726ea3f72a673c4aa86))
* **openbao_secrets:** fetch apps/docs-router-snapshot only when its flag is on ([#1258](https://github.com/dryvist/ansible-proxmox-ai/issues/1258)) ([0bc2d46](https://github.com/dryvist/ansible-proxmox-ai/commit/0bc2d46376ffe81b5661d610468a38d2639ba42c))
* **openbao_secrets:** fetch the qwen-code and open-llm router key paths ([8172ea0](https://github.com/dryvist/ansible-proxmox-ai/commit/8172ea0a882cafeb357c6715082fccaedbf28427))
* **openbao_secrets:** fetch the qwen-code and open-llm router key paths ([#1390](https://github.com/dryvist/ansible-proxmox-ai/issues/1390)) ([27c0b1e](https://github.com/dryvist/ansible-proxmox-ai/commit/27c0b1e86347835453b12eaff77a5ef7069a7664))
* **openbao_secrets:** fetch the sandbox-agent domain only when a router is in the run ([#1434](https://github.com/dryvist/ansible-proxmox-ai/issues/1434)) ([e0c874e](https://github.com/dryvist/ansible-proxmox-ai/commit/e0c874ed26454fde80f7153e1a8a3d1209fc3a5a))
* **openbao_secrets:** gate the sandbox-agent fetch on a declared read flag ([#1436](https://github.com/dryvist/ansible-proxmox-ai/issues/1436)) ([ae625e1](https://github.com/dryvist/ansible-proxmox-ai/commit/ae625e1c610e2fe5c9458a80b1866d6204af5e8c))
* **openbao_secrets:** read the assistant guest router key bucket ([1817ecb](https://github.com/dryvist/ansible-proxmox-ai/commit/1817ecb06931b7e0b9945ec5262b17439ac1b959))
* **openbao_secrets:** read the assistant guest router key bucket ([#1341](https://github.com/dryvist/ansible-proxmox-ai/issues/1341)) ([64a4d68](https://github.com/dryvist/ansible-proxmox-ai/commit/64a4d689be2c2875e2db5e0675ac258ba9fc0b1f))
* **openbao_secrets:** require distinct AppRole env prefixes across all domains ([edca02d](https://github.com/dryvist/ansible-proxmox-ai/commit/edca02db2be0df9c49b3971eee6ac30c6dfafcf3))
* **openbao_secrets:** run the endpoint health probe in check mode ([#1225](https://github.com/dryvist/ansible-proxmox-ai/issues/1225)) ([18853fd](https://github.com/dryvist/ansible-proxmox-ai/commit/18853fddb48fc000deaf0ccbd209a6ad629777d7))
* **openbao-secrets:** gate the orchestrator key path until the apps policy grants it ([4e48d1e](https://github.com/dryvist/ansible-proxmox-ai/commit/4e48d1ee1eeafc17b765b5b5b5ebd7499b752370))
* **openbao-secrets:** gate the orchestrator key path until the apps policy grants it ([#1412](https://github.com/dryvist/ansible-proxmox-ai/issues/1412)) ([8bf71b0](https://github.com/dryvist/ansible-proxmox-ai/commit/8bf71b0d14c202534e623f53091f6b4f569bf077))
* **router:** project registry ZDR in provider config ([#1208](https://github.com/dryvist/ansible-proxmox-ai/issues/1208)) ([b4302d9](https://github.com/dryvist/ansible-proxmox-ai/commit/b4302d9e1131e2f0910ef98384b5f5d418f7b26d))
* run read-only probes in check mode ([#1340](https://github.com/dryvist/ansible-proxmox-ai/issues/1340)) ([26718ae](https://github.com/dryvist/ansible-proxmox-ai/commit/26718ae267eaef91a1b8b905800e9466f4410b79))
* seed one benchmark router key ([802fbe5](https://github.com/dryvist/ansible-proxmox-ai/commit/802fbe554a8ad122f6673360762b813963c080b8))
* seed one benchmark router key ([a79afca](https://github.com/dryvist/ansible-proxmox-ai/commit/a79afcad45cfe6cca2b186ec82a82dcc567ba6de))
* source router keys from shared catalog ([#1175](https://github.com/dryvist/ansible-proxmox-ai/issues/1175)) ([55d7db3](https://github.com/dryvist/ansible-proxmox-ai/commit/55d7db30af4ffd3ebfbf6003c8b20c43bc4dd24b))
* **test:** correct OpenCode hint count assertion ([8084444](https://github.com/dryvist/ansible-proxmox-ai/commit/8084444a4c5db815ee47850bf9f4f02ce9247e08))
* **test:** follow the router subagent helper in the alias contract ([#1221](https://github.com/dryvist/ansible-proxmox-ai/issues/1221)) ([b620bb2](https://github.com/dryvist/ansible-proxmox-ai/commit/b620bb21fbc2029cd0b285b1e2a4daff07e80912))
* **vllm:** restore medium-a concurrency and sweep cells ([#1173](https://github.com/dryvist/ansible-proxmox-ai/issues/1173)) ([812234a](https://github.com/dryvist/ansible-proxmox-ai/commit/812234a6681438e292d4f9a97823ff43fe7d2de6))


### Performance

* **hermes_agent:** read cron jobs and markers once per converge ([#1435](https://github.com/dryvist/ansible-proxmox-ai/issues/1435)) ([4a3a3a6](https://github.com/dryvist/ansible-proxmox-ai/commit/4a3a3a6ddde7340368aa86782cdfe6d17ed3b88c))
* **langfuse_docker:** restore upstream ingestion concurrency and enable seen-event cache ([#1367](https://github.com/dryvist/ansible-proxmox-ai/issues/1367)) ([4a3b220](https://github.com/dryvist/ansible-proxmox-ai/commit/4a3b2207942c2d04c846daceb3dc7379bcfd19f3))
* **langfuse:** process 40 ingestion and 10 OTel jobs at once per worker ([#1265](https://github.com/dryvist/ansible-proxmox-ai/issues/1265)) ([d915871](https://github.com/dryvist/ansible-proxmox-ai/commit/d915871511c2292df89726183c3957629803eac9))
* **langfuse:** run one worker process and remove orphaned services ([#1269](https://github.com/dryvist/ansible-proxmox-ai/issues/1269)) ([d4cddab](https://github.com/dryvist/ansible-proxmox-ai/commit/d4cddaba455969d68e3e2960c8f82cd295c7b146))
* **langfuse:** run two worker processes ([#1267](https://github.com/dryvist/ansible-proxmox-ai/issues/1267)) ([1853c24](https://github.com/dryvist/ansible-proxmox-ai/commit/1853c240bc9ff054ae53db816edf57e355b65bc0))
* **langfuse:** set object-storage socket limits to 100 ([#1263](https://github.com/dryvist/ansible-proxmox-ai/issues/1263)) ([0e7e5f8](https://github.com/dryvist/ansible-proxmox-ai/commit/0e7e5f8e2e770351cda7b4e0172a04ae8f73a7fa))
* **llm-router:** resolve the primary serving model without the alias map ([#1233](https://github.com/dryvist/ansible-proxmox-ai/issues/1233)) ([4ac2d74](https://github.com/dryvist/ansible-proxmox-ai/commit/4ac2d74081d3bced9f9c8d17289a768ce1bb8f87))
* **pre-commit:** lint only staged files with ansible-lint ([#1255](https://github.com/dryvist/ansible-proxmox-ai/issues/1255)) ([7bd7f49](https://github.com/dryvist/ansible-proxmox-ai/commit/7bd7f490a7a42ef60648b1ac1ada2a1ca41cdf71))


### Miscellaneous

* release 1.0.0 ([9162688](https://github.com/dryvist/ansible-proxmox-ai/commit/9162688d8b0c224e7502f2d39382d8caf0892e0e))
* **release:** cut the next release as 2.0.0 ([#1438](https://github.com/dryvist/ansible-proxmox-ai/issues/1438)) ([a04d1af](https://github.com/dryvist/ansible-proxmox-ai/commit/a04d1af22428d270cd23285fc17b5d6c5586b1fe))

## [1.2.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v1.1.0...v1.2.0) (2026-10-13)


### Features

* **agentgateway_docker:** require the owner's agent key on owned system routes ([62e3125](https://github.com/dryvist/ansible-proxmox-ai/commit/62e31258bfe3b0736d6d948327c9ef565ee3eaf1))
* **agentgateway_docker:** require the owner's agent key on owned system routes ([#1382](https://github.com/dryvist/ansible-proxmox-ai/issues/1382)) ([c586725](https://github.com/dryvist/ansible-proxmox-ai/commit/c586725e6b2bfc6f269c64f0158f0e9d479420a0))
* **agentgateway:** add the Nautobot OpenAPI target ([#1392](https://github.com/dryvist/ansible-proxmox-ai/issues/1392)) ([45a24d2](https://github.com/dryvist/ansible-proxmox-ai/commit/45a24d29242e0d3eda97b7bf81feb6b6b426b347))
* **agentgateway:** define Nautobot OpenAPI read allowlist ([81d1a2f](https://github.com/dryvist/ansible-proxmox-ai/commit/81d1a2fb5658f75d8d5d1b6363d52a7133c05fe9))
* **agentgateway:** fetch filtered Nautobot OpenAPI schema ([3c8dace](https://github.com/dryvist/ansible-proxmox-ai/commit/3c8dace1f39bb7d9383c7feda66bfa67083d1bc8))
* **agentgateway:** route Nautobot through OpenAPI target ([a456b38](https://github.com/dryvist/ansible-proxmox-ai/commit/a456b38e197ca3dce6cac614ff88504e66769805))
* **clickhouse_docker:** converge the dedicated ClickHouse guest and let Langfuse select it ([#1373](https://github.com/dryvist/ansible-proxmox-ai/issues/1373)) ([e9b9a5b](https://github.com/dryvist/ansible-proxmox-ai/commit/e9b9a5bb30079c08551335456f01a1be51ad7d2a))
* **hermes_agent:** add the hourly local-LLM stats cron ([2f6d2dd](https://github.com/dryvist/ansible-proxmox-ai/commit/2f6d2dd3d43fa5fb576d3d1dd2b785732b478522))
* **hermes_agent:** add the Kanban orchestrator profile ([392a028](https://github.com/dryvist/ansible-proxmox-ai/commit/392a028d9d354549bab1ae43feee582a7f71c873))
* **hermes_agent:** apply context limits from the nix-hermes bundle ([6512dd0](https://github.com/dryvist/ansible-proxmox-ai/commit/6512dd00f0d50307e56a8b6f180150ceadc89876))
* **hermes_agent:** hourly local-LLM stats cron with Slack reaction feedback ([#1404](https://github.com/dryvist/ansible-proxmox-ai/issues/1404)) ([9c0b5e7](https://github.com/dryvist/ansible-proxmox-ai/commit/9c0b5e75231d8507833a4cf711708ec5f3308915))
* **hermes_agent:** let a profile entry pick its own Hindsight bank ([a23587f](https://github.com/dryvist/ansible-proxmox-ai/commit/a23587f9cda8962002675cecbe1cfbe52c3f8415))
* **hermes_agent:** limit Kanban to routed profile Cron calls ([0515db2](https://github.com/dryvist/ansible-proxmox-ai/commit/0515db2e1757830f251d1ffca0ea0e714cb9b593))
* **hermes_agent:** orchestrator profile, scoped Kanban, and bundle context limits ([#1395](https://github.com/dryvist/ansible-proxmox-ai/issues/1395)) ([a9cab22](https://github.com/dryvist/ansible-proxmox-ai/commit/a9cab22af2155a014a8aac769680b3c15cc71c04))
* **hermes_agent:** route Slack reactions on bot posts to the agent ([22c29b6](https://github.com/dryvist/ansible-proxmox-ai/commit/22c29b61eddaa51062cf4cd305e1fc31c0f946f2))
* **hermes-agent:** pin nix-hermes v0.21.0 and source profile SOUL addenda from the bundle ([#1405](https://github.com/dryvist/ansible-proxmox-ai/issues/1405)) ([c2a1c6d](https://github.com/dryvist/ansible-proxmox-ai/commit/c2a1c6df1823c42257888d859fb610620aadcf96))
* **hermes-agent:** source profile SOUL addenda from bundle ([2e2e8de](https://github.com/dryvist/ansible-proxmox-ai/commit/2e2e8de549764ac5e40147d02b3ef7e9791ebacb))
* **hermes:** seed and register the orchestrator profile router key ([605608f](https://github.com/dryvist/ansible-proxmox-ai/commit/605608fb91e31fd3b146cef9acf10e7ee8aae6ef))
* **hermes:** seed and register the orchestrator profile router key ([#1407](https://github.com/dryvist/ansible-proxmox-ai/issues/1407)) ([4639c8b](https://github.com/dryvist/ansible-proxmox-ai/commit/4639c8b9b37001cb5f46b6690f5d2095ae58029d))
* **llm_router:** give the CI review keys their own medium fallback tails ([473c139](https://github.com/dryvist/ansible-proxmox-ai/commit/473c13901a2056dec3661e17ad468c91582c5f2e))
* **llm_router:** give the CI review keys their own medium fallback tails ([#1389](https://github.com/dryvist/ansible-proxmox-ai/issues/1389)) ([745b267](https://github.com/dryvist/ansible-proxmox-ai/commit/745b2672e450b648975fab3a89154856257e3307))
* **llm-router:** render per-token rates from the upstream price file ([#1403](https://github.com/dryvist/ansible-proxmox-ai/issues/1403)) ([012f33e](https://github.com/dryvist/ansible-proxmox-ai/commit/012f33e60e03e7eb2479faaa1db8667352226ff4))
* **llm-router:** resolve per-token rates from the upstream price file ([277c964](https://github.com/dryvist/ansible-proxmox-ai/commit/277c964e54e0350c91cb1cf903e766272018b894))
* **llm-router:** schedule the native price map reload ([704271b](https://github.com/dryvist/ansible-proxmox-ai/commit/704271bb91ef32a0b5f2f5e2f8382d2d9b5dddb9))
* **llm-router:** schedule the native price map reload ([#1396](https://github.com/dryvist/ansible-proxmox-ai/issues/1396)) ([8ecc671](https://github.com/dryvist/ansible-proxmox-ai/commit/8ecc67117d5590b36123aa792699efd134ef83e4))
* **llm:** serve the small model from the pinned GPU guest ([#1401](https://github.com/dryvist/ansible-proxmox-ai/issues/1401)) ([79b4f9c](https://github.com/dryvist/ansible-proxmox-ai/commit/79b4f9ccf599f31a5fd12a31427a9236511cf3df))


### Bug Fixes

* **agentgateway_docker:** request the embed capability name for docs search ([d894ff7](https://github.com/dryvist/ansible-proxmox-ai/commit/d894ff70960b568fbdd26e5cee813aa369bbe47b))
* **agentgateway_docker:** request the embed capability name for docs search ([#1388](https://github.com/dryvist/ansible-proxmox-ai/issues/1388)) ([f238590](https://github.com/dryvist/ansible-proxmox-ai/commit/f2385902600fe06caacf13144c46d52d54ebfe96))
* **ai-runner:** keep the success push disabled when the ntfy topic is empty ([dd24d02](https://github.com/dryvist/ansible-proxmox-ai/commit/dd24d028452e6cb8bda0c6e7c591bf234dc8a79b))
* **ai-runner:** route successes to status topic ([eccb11d](https://github.com/dryvist/ansible-proxmox-ai/commit/eccb11d522650b80e466524528780a0583948d4e))
* **ci:** pack the Router contract shards by measured minutes ([#1393](https://github.com/dryvist/ansible-proxmox-ai/issues/1393)) ([c7db173](https://github.com/dryvist/ansible-proxmox-ai/commit/c7db173323608677294c1a9257951d1a44953122))
* **clickhouse_docker:** name the environment in the missing-password messages ([3c070ed](https://github.com/dryvist/ansible-proxmox-ai/commit/3c070ed06c044edfb631ad75635e3a72f0dbb53f))
* **clickhouse_docker:** read the metrics port from the published constant ([d20bc14](https://github.com/dryvist/ansible-proxmox-ai/commit/d20bc144c9c59cceaabe47a98a20821741771603))
* **clickhouse_docker:** read the metrics port from the published constant ([#1394](https://github.com/dryvist/ansible-proxmox-ai/issues/1394)) ([ebdb810](https://github.com/dryvist/ansible-proxmox-ai/commit/ebdb810d20e3773455967a40a0976b054d42eaef))
* **hermes_agent:** reject empty router keys before rendering secrets ([9de89c0](https://github.com/dryvist/ansible-proxmox-ai/commit/9de89c0f45d251d890989d4907dbea04a39e4ea4))
* **hindsight_docker:** switch model thinking off for Hindsight LLM requests ([57fe6c6](https://github.com/dryvist/ansible-proxmox-ai/commit/57fe6c6fe87eafeecf77710ba3dd53a578d2fecb))
* **hindsight_docker:** switch model thinking off for Hindsight LLM requests ([#1402](https://github.com/dryvist/ansible-proxmox-ai/issues/1402)) ([ed37593](https://github.com/dryvist/ansible-proxmox-ai/commit/ed3759351d1b3e28079a76c644bdb09089e4bae6))
* **llm_router:** hand router hosts only the Hermes profile names ([b3efd98](https://github.com/dryvist/ansible-proxmox-ai/commit/b3efd98a7ae58587cce94ff5658c14b7affac7df))
* **llm_router:** hand router hosts only the Hermes profile names ([#1406](https://github.com/dryvist/ansible-proxmox-ai/issues/1406)) ([1a3d2cb](https://github.com/dryvist/ansible-proxmox-ai/commit/1a3d2cb7470c0e1d2eb56f454482a15f669cb4c4))
* **llm_router:** order route-group members by input price ([74a0daf](https://github.com/dryvist/ansible-proxmox-ai/commit/74a0daffaaaa6ccfc02587e367146560b86f9d6e))
* **llm_router:** order route-group members by input price ([#1387](https://github.com/dryvist/ansible-proxmox-ai/issues/1387)) ([c731146](https://github.com/dryvist/ansible-proxmox-ai/commit/c73114644dbb826a3c115168a3a93e5f6c1a8b9e))
* **llm-router:** deploy the exfiltration matcher into the bundled category folder ([#1398](https://github.com/dryvist/ansible-proxmox-ai/issues/1398)) ([42238fb](https://github.com/dryvist/ansible-proxmox-ai/commit/42238fb3c91e6a98601bd06ef5f2397c6ca3adb8))
* **llm-router:** group drift notifications by file ([77a4767](https://github.com/dryvist/ansible-proxmox-ai/commit/77a4767bdf9f566e4a2fa22dbbe59dc603e31cfa))
* **llm-router:** group drift notifications by file and route job successes to status ([#1385](https://github.com/dryvist/ansible-proxmox-ai/issues/1385)) ([2a6f5ff](https://github.com/dryvist/ansible-proxmox-ai/commit/2a6f5ffd4912f16ae21e04d1a3a4d1c7455a7b06))
* **openbao_secrets:** fetch the qwen-code and open-llm router key paths ([8172ea0](https://github.com/dryvist/ansible-proxmox-ai/commit/8172ea0a882cafeb357c6715082fccaedbf28427))
* **openbao_secrets:** fetch the qwen-code and open-llm router key paths ([#1390](https://github.com/dryvist/ansible-proxmox-ai/issues/1390)) ([27c0b1e](https://github.com/dryvist/ansible-proxmox-ai/commit/27c0b1e86347835453b12eaff77a5ef7069a7664))

## [1.1.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v1.0.0...v1.1.0) (2026-10-12)


### Features

* **hermes_agent:** add opt-in native A2A listener and peers ([#1343](https://github.com/dryvist/ansible-proxmox-ai/issues/1343)) ([c81a893](https://github.com/dryvist/ansible-proxmox-ai/commit/c81a893d6be3ed1503d250974ab80ce53616687a))
* **hermes_agent:** derive roster identity and Slack channels ([#1352](https://github.com/dryvist/ansible-proxmox-ai/issues/1352)) ([a4c968a](https://github.com/dryvist/ansible-proxmox-ai/commit/a4c968a492cd9a195bec8f66a2ca722928948550))
* **hermes_agent:** render owned MCP servers with the agent gateway key ([e301e18](https://github.com/dryvist/ansible-proxmox-ai/commit/e301e180ca2389282d75368ad71e40bf52cc59d5))
* **hermes_agent:** render owned MCP servers with the agent gateway key ([#1366](https://github.com/dryvist/ansible-proxmox-ai/issues/1366)) ([aaec760](https://github.com/dryvist/ansible-proxmox-ai/commit/aaec7602439c837ea10b4185312e024ce719832a))
* **hermes_agent:** replace splunk-license cron with splunk-health ([#1251](https://github.com/dryvist/ansible-proxmox-ai/issues/1251)) ([263d1d8](https://github.com/dryvist/ansible-proxmox-ai/commit/263d1d8a32fa5a515282e1e4c89f40d7f79a6e52))
* **hermes_agent:** route Splunk cron jobs by roster owner ([#1356](https://github.com/dryvist/ansible-proxmox-ai/issues/1356)) ([bba293c](https://github.com/dryvist/ansible-proxmox-ai/commit/bba293cd19a701ee8b307ef6c7e425508e046f1f))
* **hermes:** fast local bot-PR triage for manual repos ([#1325](https://github.com/dryvist/ansible-proxmox-ai/issues/1325)) ([0861ba1](https://github.com/dryvist/ansible-proxmox-ai/commit/0861ba19a3043fc5f1ad261a985ffc6e8baafbab))
* **hermes:** let direct cron jobs pin a model and provider ([59c20aa](https://github.com/dryvist/ansible-proxmox-ai/commit/59c20aa2265b45b79937112b7bf448078119ba72))
* **hermes:** run bot-pr-triage every 15 minutes on the review-local model ([29b42e7](https://github.com/dryvist/ansible-proxmox-ai/commit/29b42e739ac136a5d7aee8b74267f4187b582221))
* **inventory:** bind roster agents in the Hermes inventory ([#1348](https://github.com/dryvist/ansible-proxmox-ai/issues/1348)) ([ed3d7e4](https://github.com/dryvist/ansible-proxmox-ai/commit/ed3d7e47e2611953beb8b0a26161260b9b1dc656))
* **llm_router:** daily per-key budgets ([#1250](https://github.com/dryvist/ansible-proxmox-ai/issues/1250)) ([7963784](https://github.com/dryvist/ansible-proxmox-ai/commit/796378437af58963717d790b2c013b12d0ee18f8))
* **llm_router:** remove the openrouter/* passthrough and register its in-use models ([#1270](https://github.com/dryvist/ansible-proxmox-ai/issues/1270)) ([5249d6a](https://github.com/dryvist/ansible-proxmox-ai/commit/5249d6ab466fec1017eb363b2a08ddd0efed3336))
* **llm-router:** add read-only router database preflight ([#1288](https://github.com/dryvist/ansible-proxmox-ai/issues/1288)) ([f0a5655](https://github.com/dryvist/ansible-proxmox-ai/commit/f0a56558cca2acd422e65ba901ee8c3055f8c368))
* **llm-router:** allow only per-route client fields for the CI key ([#1303](https://github.com/dryvist/ansible-proxmox-ai/issues/1303)) ([fd6b17c](https://github.com/dryvist/ansible-proxmox-ai/commit/fd6b17c9f9267a2dd8ca7ebe5a623029844849b8))
* **llm-router:** CI-only Luna fallback for review-private ([#1286](https://github.com/dryvist/ansible-proxmox-ai/issues/1286)) ([3c35cff](https://github.com/dryvist/ansible-proxmox-ai/commit/3c35cffca467b19988f702b3d949ac56c433bbfe))
* **llm-router:** enable the docs-router-snapshot key ([#1304](https://github.com/dryvist/ansible-proxmox-ai/issues/1304)) ([0f3bad0](https://github.com/dryvist/ansible-proxmox-ai/commit/0f3bad095f2ab2906752ad9cdbefe46cce3cdba0))
* **llm-router:** enable the github-actions-oss key and its apps path ([b68dd05](https://github.com/dryvist/ansible-proxmox-ai/commit/b68dd05adfb781eeb54a364697130b9340d9f7dd))
* **llm-router:** pin the CI key to chat completions at the registry effort ([#1290](https://github.com/dryvist/ansible-proxmox-ai/issues/1290)) ([a73cde0](https://github.com/dryvist/ansible-proxmox-ai/commit/a73cde012c5c7da6fecbec5b94c97a9991b78b9b))
* **llm-router:** route model names through capability groups ([#1298](https://github.com/dryvist/ansible-proxmox-ai/issues/1298)) ([c3e5fca](https://github.com/dryvist/ansible-proxmox-ai/commit/c3e5fcae338b36e462382be1b7fb2c1127b1a917))
* **llm-router:** set llm_router_oss_ci_key_enabled to true ([#1332](https://github.com/dryvist/ansible-proxmox-ai/issues/1332)) ([178a995](https://github.com/dryvist/ansible-proxmox-ai/commit/178a995b23a1327d20e58c84566ce7c12e15b7ee))
* **llm-router:** set the Hermes key daily budget ([#1333](https://github.com/dryvist/ansible-proxmox-ai/issues/1333)) ([25758da](https://github.com/dryvist/ansible-proxmox-ai/commit/25758dadd1a6e24c36f8aee26326c4287d2feb7f))
* **openbao_secrets:** add router and gateway reader domains for roster agent keys ([98a0cca](https://github.com/dryvist/ansible-proxmox-ai/commit/98a0cca3583fe193d997efc08c0e1262d9ce875f))
* **openbao_secrets:** add router and gateway reader domains for roster agent keys ([#1358](https://github.com/dryvist/ansible-proxmox-ai/issues/1358)) ([12e0c4f](https://github.com/dryvist/ansible-proxmox-ai/commit/12e0c4fb3c5b93211bbb05630f1d07e319861fde))
* **openbao_secrets:** drop owned MCP paths from legacy fetch domains ([#1362](https://github.com/dryvist/ansible-proxmox-ai/issues/1362)) ([c69f8a4](https://github.com/dryvist/ansible-proxmox-ai/commit/c69f8a47b002c1d45334e4e6c6a68b082cf83b95))
* **openbao_secrets:** fetch roster agent secret domains ([#1353](https://github.com/dryvist/ansible-proxmox-ai/issues/1353)) ([2cf64fa](https://github.com/dryvist/ansible-proxmox-ai/commit/2cf64fae91683657bfe1e4a12179e34c16584f1e))
* **router:** lint alias sources, seed roles only when absent, report untracked database models ([#1254](https://github.com/dryvist/ansible-proxmox-ai/issues/1254)) ([5141e3d](https://github.com/dryvist/ansible-proxmox-ai/commit/5141e3de910b3f95057d3a46f0e4c19267ddfd0d))


### Bug Fixes

* **agent-prompts:** build the prompt catalog in check mode ([#1336](https://github.com/dryvist/ansible-proxmox-ai/issues/1336)) ([eea71d3](https://github.com/dryvist/ansible-proxmox-ai/commit/eea71d3a10b1f4184dad5a4ef332f7c9e4c26dad))
* **ci:** give the data contract job the 15-minute pull request cap ([#1318](https://github.com/dryvist/ansible-proxmox-ai/issues/1318)) ([7610272](https://github.com/dryvist/ansible-proxmox-ai/commit/7610272dacfd1aff43e3128a73b00dcd3e6e08a2))
* **ci:** scope contract checks, fail closed to the full suite, and bound shard time ([#1231](https://github.com/dryvist/ansible-proxmox-ai/issues/1231)) ([36c7860](https://github.com/dryvist/ansible-proxmox-ai/commit/36c78604a5aa192ce9017c1307e72706e4677f86))
* **ci:** size the Molecule job timeout from the slowest scenario ([#1301](https://github.com/dryvist/ansible-proxmox-ai/issues/1301)) ([b039278](https://github.com/dryvist/ansible-proxmox-ai/commit/b03927818790621557f3b1be4b6eba3920b59aed))
* **ci:** skip release-please manifest in contract scope selection ([#1246](https://github.com/dryvist/ansible-proxmox-ai/issues/1246)) ([359c09e](https://github.com/dryvist/ansible-proxmox-ai/commit/359c09e59fef4310533c2fa2945e59856d899c78))
* **gpu-serving:** assert GPU-group membership and guard cache paths ([#1230](https://github.com/dryvist/ansible-proxmox-ai/issues/1230)) ([5cf6edc](https://github.com/dryvist/ansible-proxmox-ai/commit/5cf6edc6adb4d07bfc07c7355156b2b80c7fe3eb))
* **gpu:** downgrade every installed NVIDIA driver package in one transaction ([#1317](https://github.com/dryvist/ansible-proxmox-ai/issues/1317)) ([1e91492](https://github.com/dryvist/ansible-proxmox-ai/commit/1e914929b5de72b829d5941b0f4eced0516fb3ac))
* **gpu:** install NVIDIA userspace at the host module version ([#1315](https://github.com/dryvist/ansible-proxmox-ai/issues/1315)) ([aa4cca0](https://github.com/dryvist/ansible-proxmox-ai/commit/aa4cca0d58ac52df844e5434607e0c8753385e24))
* **hermes_agent:** default agentic crons to the inventory cron model ([#1339](https://github.com/dryvist/ansible-proxmox-ai/issues/1339)) ([9edc078](https://github.com/dryvist/ansible-proxmox-ai/commit/9edc0785b935440413122117822af547bdcbbf09))
* **hermes_agent:** resolve the Codex auth view from the inventory identity ([#1252](https://github.com/dryvist/ansible-proxmox-ai/issues/1252)) ([9384c73](https://github.com/dryvist/ansible-proxmox-ai/commit/9384c73d12eee1a53644b69204b0a5f0d6147897))
* **hermes_agent:** rollup separates provider-cap and stale cron failures ([#1248](https://github.com/dryvist/ansible-proxmox-ai/issues/1248)) ([f7b1358](https://github.com/dryvist/ansible-proxmox-ai/commit/f7b1358d97d60debe952a75a105f01af091bfa8d))
* **hermes_agent:** run read-only probes in check mode ([#1337](https://github.com/dryvist/ansible-proxmox-ai/issues/1337)) ([a4f5b03](https://github.com/dryvist/ansible-proxmox-ai/commit/a4f5b03d5770526ebbe979807335e36b16ef0624))
* **hermes-agent:** build the prompt catalog in check mode ([eea71d3](https://github.com/dryvist/ansible-proxmox-ai/commit/eea71d3a10b1f4184dad5a4ef332f7c9e4c26dad))
* **hermes:** restore the bundle pin and load the fabric registry ([#1331](https://github.com/dryvist/ansible-proxmox-ai/issues/1331)) ([3490f9c](https://github.com/dryvist/ansible-proxmox-ai/commit/3490f9c4c0f0526487393db5d2dbf42c52217fa9))
* **hermes:** run bot-pr-triage hourly to keep the cron pool timeout ([c25c2c5](https://github.com/dryvist/ansible-proxmox-ai/commit/c25c2c510547b11197285e72d1b7d102d3c9ecb1))
* **hindsight-bank-dr:** run the OpenBao login, read and revoke in check mode ([66dcde8](https://github.com/dryvist/ansible-proxmox-ai/commit/66dcde811e18c7b997f357f06eabc9b207da2e8d))
* **hindsight-bank-dr:** run the OpenBao login, read and revoke in check mode ([#1334](https://github.com/dryvist/ansible-proxmox-ai/issues/1334)) ([74a399f](https://github.com/dryvist/ansible-proxmox-ai/commit/74a399f576c362f7f3d7a3ed621b2d70f1d30aed))
* **langflow_docker:** disable gunicorn preload so workers keep superuser credentials ([93654a8](https://github.com/dryvist/ansible-proxmox-ai/commit/93654a8673b3e9146d0b09a68461760e7ca36a04))
* **langflow_docker:** set gunicorn preload to false ([946dce2](https://github.com/dryvist/ansible-proxmox-ai/commit/946dce2d7de27d07f4026f3881643f81074b9ea6))
* **langfuse:** declare text_log once so its TTL applies ([#1262](https://github.com/dryvist/ansible-proxmox-ai/issues/1262)) ([9b7dd44](https://github.com/dryvist/ansible-proxmox-ai/commit/9b7dd4415bce9413c75f896837a8271f0e36fd76))
* **langfuse:** gate the code-eval dispatcher and normalize Brier predictions ([#1228](https://github.com/dryvist/ansible-proxmox-ai/issues/1228)) ([ea98832](https://github.com/dryvist/ansible-proxmox-ai/commit/ea988323eff4300c60206cf6cb9ba1c2f696d9b9))
* **langfuse:** log ClickHouse at information and expire its system logs ([#1257](https://github.com/dryvist/ansible-proxmox-ai/issues/1257)) ([a50a09d](https://github.com/dryvist/ansible-proxmox-ai/commit/a50a09d20a6c636961db9b22d015d192b13974c1))
* **langfuse:** retry the router connection upsert after a restart ([#1268](https://github.com/dryvist/ansible-proxmox-ai/issues/1268)) ([4665470](https://github.com/dryvist/ansible-proxmox-ai/commit/46654709a149cf58d4c26795e9961f6f3475c302))
* **langfuse:** skip the per-event ClickHouse read during ingestion ([#1256](https://github.com/dryvist/ansible-proxmox-ai/issues/1256)) ([1ea8c03](https://github.com/dryvist/ansible-proxmox-ai/commit/1ea8c0391b0e824e6cad22604470534a10f7601a))
* **llama_cpp:** skip release install consumers in check mode ([#1349](https://github.com/dryvist/ansible-proxmox-ai/issues/1349)) ([6313eca](https://github.com/dryvist/ansible-proxmox-ai/commit/6313eca01a29592e5aa206c92d0a68abf9155ade))
* **llama-cpp:** stop managing ownership of the read-only models mount ([#1309](https://github.com/dryvist/ansible-proxmox-ai/issues/1309)) ([b9b140d](https://github.com/dryvist/ansible-proxmox-ai/commit/b9b140d4328681dd6a179d3e7d8a35469a60879f))
* **llamacpp-release:** retry the pinned release asset download ([#1321](https://github.com/dryvist/ansible-proxmox-ai/issues/1321)) ([df9ca27](https://github.com/dryvist/ansible-proxmox-ai/commit/df9ca27a2029c9eb4516c2aff86d3e0079bb385e))
* **llm_router:** accept capability names in preflight checks ([#1346](https://github.com/dryvist/ansible-proxmox-ai/issues/1346)) ([b29ce89](https://github.com/dryvist/ansible-proxmox-ai/commit/b29ce89ebb74607e670dbc4cb9a0018060574b74))
* **llm_router:** keep cache_control when merging system content ([#1351](https://github.com/dryvist/ansible-proxmox-ai/issues/1351)) ([52b0456](https://github.com/dryvist/ansible-proxmox-ai/commit/52b0456c01de0a81ec2b005644238e7fa211f216))
* **llm_router:** keep local keys on capability names ([#1350](https://github.com/dryvist/ansible-proxmox-ai/issues/1350)) ([7550b2f](https://github.com/dryvist/ansible-proxmox-ai/commit/7550b2fde37c151578b8ee580265bbb44c239138))
* **llm_router:** merge Anthropic system content in the deployment hook ([#1347](https://github.com/dryvist/ansible-proxmox-ai/issues/1347)) ([f5afff5](https://github.com/dryvist/ansible-proxmox-ai/commit/f5afff5ec69bcc024c26af4d30e269612bb8a912))
* **llm-router:** compare the gate by physical id and resolve the large and brain capabilities ([#1335](https://github.com/dryvist/ansible-proxmox-ai/issues/1335)) ([2248ee9](https://github.com/dryvist/ansible-proxmox-ai/commit/2248ee97ea00990f47d8723b7f66f09c1a60beb5))
* **llm-router:** default thinking off for CI key chat calls to review roles ([1224d42](https://github.com/dryvist/ansible-proxmox-ai/commit/1224d42067f34bda991c3155ee82547aa7533964))
* **llm-router:** default thinking off for CI key chat calls to review roles ([#1320](https://github.com/dryvist/ansible-proxmox-ai/issues/1320)) ([2ad6a4e](https://github.com/dryvist/ansible-proxmox-ai/commit/2ad6a4ecbf9c9a10f22cc5e5fbf4438e62ea239b))
* **llm-router:** default thinking off for the github-actions-oss-interim key ([#1330](https://github.com/dryvist/ansible-proxmox-ai/issues/1330)) ([9efb4a1](https://github.com/dryvist/ansible-proxmox-ai/commit/9efb4a1bd54a7986024f9603c9880ba666eb35fe))
* **llm-router:** fall back from an unrendered small capability ([#1338](https://github.com/dryvist/ansible-proxmox-ai/issues/1338)) ([d7f4c14](https://github.com/dryvist/ansible-proxmox-ai/commit/d7f4c1408eaaf204d14974b683b6a47a034d674e))
* **llm-router:** reconcile role tags only on database-backed deployments ([#1241](https://github.com/dryvist/ansible-proxmox-ai/issues/1241)) ([840cb16](https://github.com/dryvist/ansible-proxmox-ai/commit/840cb160c5b10a2573adf7baf7aceaecc3bfa15e))
* **llm-router:** remove header-set retry and timeout values for the CI key ([#1305](https://github.com/dryvist/ansible-proxmox-ai/issues/1305)) ([e5d4ed9](https://github.com/dryvist/ansible-proxmox-ai/commit/e5d4ed900ccdcf31db93a92f23f94d7d013fe36c))
* **llm-router:** set the thinking default as a top-level chat_template_kwargs ([0251043](https://github.com/dryvist/ansible-proxmox-ai/commit/02510438ec3a8488677cfe73e6a8c600988ecd07))
* **llm-router:** wait past the Prisma toolchain timeout for liveness ([#1311](https://github.com/dryvist/ansible-proxmox-ai/issues/1311)) ([72a2538](https://github.com/dryvist/ansible-proxmox-ai/commit/72a253838510b217f453801fc60d5ae3ba9cc39a))
* **openbao_secrets:** fetch apps/docs-router-snapshot only when its flag is on ([#1258](https://github.com/dryvist/ansible-proxmox-ai/issues/1258)) ([0bc2d46](https://github.com/dryvist/ansible-proxmox-ai/commit/0bc2d46376ffe81b5661d610468a38d2639ba42c))
* **openbao_secrets:** read the assistant guest router key bucket ([1817ecb](https://github.com/dryvist/ansible-proxmox-ai/commit/1817ecb06931b7e0b9945ec5262b17439ac1b959))
* **openbao_secrets:** read the assistant guest router key bucket ([#1341](https://github.com/dryvist/ansible-proxmox-ai/issues/1341)) ([64a4d68](https://github.com/dryvist/ansible-proxmox-ai/commit/64a4d689be2c2875e2db5e0675ac258ba9fc0b1f))
* **openbao_secrets:** require distinct AppRole env prefixes across all domains ([edca02d](https://github.com/dryvist/ansible-proxmox-ai/commit/edca02db2be0df9c49b3971eee6ac30c6dfafcf3))
* run read-only probes in check mode ([#1340](https://github.com/dryvist/ansible-proxmox-ai/issues/1340)) ([26718ae](https://github.com/dryvist/ansible-proxmox-ai/commit/26718ae267eaef91a1b8b905800e9466f4410b79))


### Performance

* **langfuse:** process 40 ingestion and 10 OTel jobs at once per worker ([#1265](https://github.com/dryvist/ansible-proxmox-ai/issues/1265)) ([d915871](https://github.com/dryvist/ansible-proxmox-ai/commit/d915871511c2292df89726183c3957629803eac9))
* **langfuse:** run one worker process and remove orphaned services ([#1269](https://github.com/dryvist/ansible-proxmox-ai/issues/1269)) ([d4cddab](https://github.com/dryvist/ansible-proxmox-ai/commit/d4cddaba455969d68e3e2960c8f82cd295c7b146))
* **langfuse:** run two worker processes ([#1267](https://github.com/dryvist/ansible-proxmox-ai/issues/1267)) ([1853c24](https://github.com/dryvist/ansible-proxmox-ai/commit/1853c240bc9ff054ae53db816edf57e355b65bc0))
* **langfuse:** set object-storage socket limits to 100 ([#1263](https://github.com/dryvist/ansible-proxmox-ai/issues/1263)) ([0e7e5f8](https://github.com/dryvist/ansible-proxmox-ai/commit/0e7e5f8e2e770351cda7b4e0172a04ae8f73a7fa))
* **pre-commit:** lint only staged files with ansible-lint ([#1255](https://github.com/dryvist/ansible-proxmox-ai/issues/1255)) ([7bd7f49](https://github.com/dryvist/ansible-proxmox-ai/commit/7bd7f490a7a42ef60648b1ac1ada2a1ca41cdf71))

## [1.0.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.69.0...v1.0.0) (2026-10-09)


### Features

* **ansible:** split GPU serving engines into dedicated roles ([eb4e122](https://github.com/dryvist/ansible-proxmox-ai/commit/eb4e1227ee786c48026d459cbaf498305244082e))
* **benchmarks:** prepare Stage 0 model artifacts and evaluator dispatch ([f179a19](https://github.com/dryvist/ansible-proxmox-ai/commit/f179a19a131177ae20404612709ab3a2019b3544))
* declare local agent event callers ([a8a587d](https://github.com/dryvist/ansible-proxmox-ai/commit/a8a587d220201d30fb6adb8013e6d69eaaa0659b))
* declare local event agent callers ([d20f415](https://github.com/dryvist/ansible-proxmox-ai/commit/d20f4150744cd409e548fdade261bbdaade4f74b))
* **langfuse_docker:** seed Stage 0 evaluation data ([a2accbf](https://github.com/dryvist/ansible-proxmox-ai/commit/a2accbf7172454b2089de66881088d0984ae4190))
* **langfuse:** enable trusted code evaluator dispatch ([6edb7e7](https://github.com/dryvist/ansible-proxmox-ai/commit/6edb7e79a1134bf0b5ccf19ebe2d54331047935d))
* **langfuse:** enable trusted code evaluator dispatch ([e314ed3](https://github.com/dryvist/ansible-proxmox-ai/commit/e314ed30291277aaf506c6fc51c6cb3cd15ac20d))
* **langfuse:** pin Stage 0 evaluation data locally ([da5822c](https://github.com/dryvist/ansible-proxmox-ai/commit/da5822c1341aded1792a0f9c01948d95e57158f6))
* **llm_gpu_serving:** serve medium-b with eight parallel slots ([#1157](https://github.com/dryvist/ansible-proxmox-ai/issues/1157)) ([23ba1b3](https://github.com/dryvist/ansible-proxmox-ai/commit/23ba1b30ffc63dda4645f281069dd57430cdfabb))
* **llm-gpu-serving:** declare stress-window pause ([#1163](https://github.com/dryvist/ansible-proxmox-ai/issues/1163)) ([f213337](https://github.com/dryvist/ansible-proxmox-ai/commit/f2133374613626910a82a928a630429bf47033bc))
* **llm-router:** prioritize medium GPU primary route ([#1190](https://github.com/dryvist/ansible-proxmox-ai/issues/1190)) ([770aec8](https://github.com/dryvist/ansible-proxmox-ai/commit/770aec8c4249357a2e7bdadbe725b87ae9e2b986))
* **llm-router:** serve local roles from the medium GPU deployment first ([#1220](https://github.com/dryvist/ansible-proxmox-ai/issues/1220)) ([87129e1](https://github.com/dryvist/ansible-proxmox-ai/commit/87129e1a9907821fe5bfc0875a384a0af771f4a7))
* **llm-serving:** add GLM-5.3-Flash profile ([#1158](https://github.com/dryvist/ansible-proxmox-ai/issues/1158)) ([106671a](https://github.com/dryvist/ansible-proxmox-ai/commit/106671a62a6fbc003f2f62c7b157f881311f9e82))
* **llm-serving:** add shared 16gb GPU profile ([731d829](https://github.com/dryvist/ansible-proxmox-ai/commit/731d829b68f12a44c38a60eb1bc7adc4cf65a2db))
* **llm-serving:** add shared 16gb GPU profile ([59a953a](https://github.com/dryvist/ansible-proxmox-ai/commit/59a953a57a7a44d036ab9167a37eef9a514b8fa5))
* **llm:** enforce consumer trace and benchmark metadata ([#1160](https://github.com/dryvist/ansible-proxmox-ai/issues/1160)) ([e031c4e](https://github.com/dryvist/ansible-proxmox-ai/commit/e031c4e6691026989f026455f51926a99a92784a))
* **model-registry:** mark superseded models old ([605b8fc](https://github.com/dryvist/ansible-proxmox-ai/commit/605b8fcba2e45747ace641f6067cf02692c78e87))
* prepare Stage 0 benchmark models and evaluator dispatch ([cbfccee](https://github.com/dryvist/ansible-proxmox-ai/commit/cbfccee1cc027898b271affd809715ca33d49c74))
* prepare Stage 0 benchmark models and evaluator dispatch ([a1e4386](https://github.com/dryvist/ansible-proxmox-ai/commit/a1e4386245d62d1cac37c3871b2433af4ffe339f))
* register Stage 0 model task metadata ([13dfd86](https://github.com/dryvist/ansible-proxmox-ai/commit/13dfd861fdc166d1b5cf9391a0402017d53056e9))
* **router:** enforce sensitivity-aware deployment routing ([#1170](https://github.com/dryvist/ansible-proxmox-ai/issues/1170)) ([d6f27d9](https://github.com/dryvist/ansible-proxmox-ai/commit/d6f27d9fb46e4699151d04f635d3c6e870a7a395))
* **vllm:** add 262k Qwen sweep variants ([c4beb26](https://github.com/dryvist/ansible-proxmox-ai/commit/c4beb26e0c9be605358e12ffb36b2bc08f1ea375))
* **vllm:** add 262k Qwen sweep variants ([ccd9bef](https://github.com/dryvist/ansible-proxmox-ai/commit/ccd9bef6e1396944763aa6e77867dfafcb87929d))
* **vllm:** add inactive Pro 6000 sweep profiles ([#1165](https://github.com/dryvist/ansible-proxmox-ai/issues/1165)) ([989ddda](https://github.com/dryvist/ansible-proxmox-ai/commit/989dddab9a6a470b42f914b48a06cf09b83850ee))


### Bug Fixes

* align event router aliases with OpenBao paths ([3031e2b](https://github.com/dryvist/ansible-proxmox-ai/commit/3031e2b476236b02fd67ab33df79aac2f2cd774b))
* align seed coverage and campaign dimensions ([de4b740](https://github.com/dryvist/ansible-proxmox-ai/commit/de4b74044b9e5c5c9a24f1395272aabb4e22208d))
* **benchmarks:** record enforced runtime GPU limit ([#1179](https://github.com/dryvist/ansible-proxmox-ai/issues/1179)) ([078dd29](https://github.com/dryvist/ansible-proxmox-ai/commit/078dd29512340f9d84e36fff4470c04182534533))
* **campaign:** keep dimensions within converter schema ([3324657](https://github.com/dryvist/ansible-proxmox-ai/commit/3324657d427437ac603e75f58129ce5089594740))
* **campaign:** report missing uv preflight binary ([#1174](https://github.com/dryvist/ansible-proxmox-ai/issues/1174)) ([0826b1e](https://github.com/dryvist/ansible-proxmox-ai/commit/0826b1e6ba4a869bc6ec92e90ed49a791f286c0a))
* **ci:** balance router contract batches ([#1210](https://github.com/dryvist/ansible-proxmox-ai/issues/1210)) ([da2f6a8](https://github.com/dryvist/ansible-proxmox-ai/commit/da2f6a837b178b0a80a58f3a0618fbb4bd9b883f))
* **ci:** condense global inventory comments ([#1211](https://github.com/dryvist/ansible-proxmox-ai/issues/1211)) ([adef752](https://github.com/dryvist/ansible-proxmox-ai/commit/adef752005a04dcfb25c03266cc3c75e124abd42))
* **ci:** cover contract inputs and full promotion suites ([#1201](https://github.com/dryvist/ansible-proxmox-ai/issues/1201)) ([e05bb58](https://github.com/dryvist/ansible-proxmox-ai/commit/e05bb58232c6a98bb3f9c799941eb1f5d7fba4f6))
* **ci:** declare router contract coverage ([ee76250](https://github.com/dryvist/ansible-proxmox-ai/commit/ee762502cfa9d63009bc72f47f5960911557b1d4))
* **ci:** declare router contract coverage ([cbf1a4f](https://github.com/dryvist/ansible-proxmox-ai/commit/cbf1a4f2c31d7f1311befbfa483d22161b7a6caa))
* **ci:** ensure cached Ansible requirements are complete ([3ddc00a](https://github.com/dryvist/ansible-proxmox-ai/commit/3ddc00a33329e98d124c2ed74a221a303067fc97))
* **ci:** group isolated router contract playbooks ([#1200](https://github.com/dryvist/ansible-proxmox-ai/issues/1200)) ([a8425e3](https://github.com/dryvist/ansible-proxmox-ai/commit/a8425e3ca49e8620de85ef41389b9f8a4483fa18))
* **ci:** install Galaxy requirements on cache miss ([3f0f0fb](https://github.com/dryvist/ansible-proxmox-ai/commit/3f0f0fbbcf13c4e249b5f6fd1781f17ada958707))
* **ci:** park Stage 0 router candidates ([#1188](https://github.com/dryvist/ansible-proxmox-ai/issues/1188)) ([52463c6](https://github.com/dryvist/ansible-proxmox-ai/commit/52463c6dbe0ae474fd0a9dcdc158addb78049cc6))
* **ci:** preserve router contract manifest order ([c7ee61d](https://github.com/dryvist/ansible-proxmox-ai/commit/c7ee61d85524bdbbc40fa4abb95c1a8f214b1104))
* **ci:** preserve router contract manifest order ([d429422](https://github.com/dryvist/ansible-proxmox-ai/commit/d4294226f0c46de4170a4add62335d3fd47287e0))
* **ci:** refresh pinned Galaxy cache namespace ([1a478d7](https://github.com/dryvist/ansible-proxmox-ai/commit/1a478d73c18445f28c859b37a5b4278a53df1417))
* **ci:** refresh shared workflow pin and scenario filters ([306e343](https://github.com/dryvist/ansible-proxmox-ai/commit/306e343351f7dff8f738c57a58210b0f29bb22f3))
* **ci:** register Hermes contract caller paths ([#1202](https://github.com/dryvist/ansible-proxmox-ai/issues/1202)) ([0fa938a](https://github.com/dryvist/ansible-proxmox-ai/commit/0fa938aeb3dcd200f8eaa04fe121aaedb7c5aa44))
* **ci:** repair GPU contract cache and admission checks ([31d5bf9](https://github.com/dryvist/ansible-proxmox-ai/commit/31d5bf92c98bdfe30fe9715c9619bc9fd39019e1))
* **ci:** run data contracts alongside full CI ([#1206](https://github.com/dryvist/ansible-proxmox-ai/issues/1206)) ([a98f2b9](https://github.com/dryvist/ansible-proxmox-ai/commit/a98f2b972c7cea1ac8e35c13bfb0b562812b4e7a))
* **ci:** run router matrix on matrix workflow edits ([#1212](https://github.com/dryvist/ansible-proxmox-ai/issues/1212)) ([7938d40](https://github.com/dryvist/ansible-proxmox-ai/commit/7938d40263a9a9b8d073d450dab716c93213e202))
* **ci:** run the full Molecule lifecycle ([#1198](https://github.com/dryvist/ansible-proxmox-ai/issues/1198)) ([04a114b](https://github.com/dryvist/ansible-proxmox-ai/commit/04a114b43f7e73262e6bf91b788f75a841a6c1fc))
* **ci:** schedule router contracts as independent jobs ([5dfc0b6](https://github.com/dryvist/ansible-proxmox-ai/commit/5dfc0b69ee13095204aa5749c54f0b78504a897b))
* **ci:** schedule router contracts as independent jobs ([d71c134](https://github.com/dryvist/ansible-proxmox-ai/commit/d71c1344e6213acd9f2b5ea37f1d3df6b1466ca9))
* **ci:** scope model campaign Molecule coverage ([#1181](https://github.com/dryvist/ansible-proxmox-ai/issues/1181)) ([6b06289](https://github.com/dryvist/ansible-proxmox-ai/commit/6b0628956f4d8beeb5f154db064dbabd191b3a15))
* **ci:** select focused contract coverage ([#1196](https://github.com/dryvist/ansible-proxmox-ai/issues/1196)) ([93da583](https://github.com/dryvist/ansible-proxmox-ai/commit/93da5836f4504ad93ded982bee96b8c868d54a0f))
* **ci:** use checked-out installer blob for updates ([d927974](https://github.com/dryvist/ansible-proxmox-ai/commit/d927974a700a42146221a98b0eba8a98813aae6e))
* **ci:** use native nested Docker setup ([55f7e61](https://github.com/dryvist/ansible-proxmox-ai/commit/55f7e61f2594ff19adf9408dd718540f3ec56c92))
* **ci:** use native nested Docker setup ([53c33ae](https://github.com/dryvist/ansible-proxmox-ai/commit/53c33ae949954ab9bc427d3ae0d977cce2e7afd6))
* **ci:** verify Galaxy dependencies after cache restore ([2eefb87](https://github.com/dryvist/ansible-proxmox-ai/commit/2eefb87a0dccfc067195a049a5d1d38e85cb137a))
* **ci:** verify restored Galaxy dependencies ([1854f41](https://github.com/dryvist/ansible-proxmox-ai/commit/1854f4159a33e09d3605e788cb4e784b29b55611))
* **ci:** verify restored Galaxy dependencies ([f380e25](https://github.com/dryvist/ansible-proxmox-ai/commit/f380e25852ec68565e93b90639491b31d21434de))
* declare local agent key fetch gates ([a7291df](https://github.com/dryvist/ansible-proxmox-ai/commit/a7291df5bd0c122618c358148e626c0235f5586d))
* **fabric_watchdog:** use unauthenticated LiteLLM liveness ([575d8f2](https://github.com/dryvist/ansible-proxmox-ai/commit/575d8f2bda0781658bf4b41c61d3aa3363d880fb))
* **fabric_watchdog:** use unauthenticated LiteLLM liveness ([8cf115b](https://github.com/dryvist/ansible-proxmox-ai/commit/8cf115b6d18f1c7fb8833b84849f216832ffa42d))
* **gpu:** validate benchmark-only artifacts against target output ([0cd17b4](https://github.com/dryvist/ansible-proxmox-ai/commit/0cd17b496980e29ae38691b3c0f249cffd30fcd8))
* **hermes:** log the cause of every brain-probe DOWN ([#1216](https://github.com/dryvist/ansible-proxmox-ai/issues/1216)) ([d7b646e](https://github.com/dryvist/ansible-proxmox-ai/commit/d7b646ea3603cf7486ae2ddd6f540b49137918bd))
* **hermes:** render service pulse baseline from configuration ([#1204](https://github.com/dryvist/ansible-proxmox-ai/issues/1204)) ([23f8677](https://github.com/dryvist/ansible-proxmox-ai/commit/23f8677edeadaa11eb0bcf8ae99dc2fe2a15183d))
* **hindsight:** tune retain extraction limits ([#1203](https://github.com/dryvist/ansible-proxmox-ai/issues/1203)) ([90340ce](https://github.com/dryvist/ansible-proxmox-ai/commit/90340cea57474e6aa97b8141baa1adcbca0ec5ed))
* include event keys in ZDR contract ([696dc4d](https://github.com/dryvist/ansible-proxmox-ai/commit/696dc4d5869904696fd612ab27b3e4b7ac882623))
* **inventory:** keep GPU profile var in all.yml ([#1207](https://github.com/dryvist/ansible-proxmox-ai/issues/1207)) ([4ea187e](https://github.com/dryvist/ansible-proxmox-ai/commit/4ea187edb62edeab28cb74c8b8f0c251cd9c0764))
* keep Stage 0 registry within token limits ([320c9cd](https://github.com/dryvist/ansible-proxmox-ai/commit/320c9cd99b8ed88d9902ebc26d06629a5d83b4de))
* keep Stage 0 registry within token limits ([53cf3f5](https://github.com/dryvist/ansible-proxmox-ai/commit/53cf3f51a1fe7ab3a997668dac561ff388da04a1))
* **langfuse_docker:** score incomplete decisions faithfully ([bc1562c](https://github.com/dryvist/ansible-proxmox-ai/commit/bc1562c3a6171d72223064382ffc65ec2be1bd5d))
* **llama.cpp:** pin release assets and proxy artifact downloads ([#1167](https://github.com/dryvist/ansible-proxmox-ai/issues/1167)) ([64fa290](https://github.com/dryvist/ansible-proxmox-ai/commit/64fa290bdba386867f848dc1b0c06d9140d50d0b))
* **llm_gpu_serving:** install a C compiler for Triton's runtime build ([#1155](https://github.com/dryvist/ansible-proxmox-ai/issues/1155)) ([6ff7339](https://github.com/dryvist/ansible-proxmox-ai/commit/6ff7339a5b35aa06a90b4da24593de46c34bf7e8))
* **llm_gpu_serving:** install FlashInfer kernels and CUDA toolkit ([#1156](https://github.com/dryvist/ansible-proxmox-ai/issues/1156)) ([778d21a](https://github.com/dryvist/ansible-proxmox-ai/commit/778d21ab136d6a51ae675108cc8e03ccd8e355ef))
* **llm_router:** attribute untraced keys instead of rejecting them ([#1235](https://github.com/dryvist/ansible-proxmox-ai/issues/1235)) ([44e33bd](https://github.com/dryvist/ansible-proxmox-ai/commit/44e33bd332282d317bdfd557cfad6a9bf8c053c7))
* **llm-router:** compare key budget windows and object permissions by declared fields ([#1153](https://github.com/dryvist/ansible-proxmox-ai/issues/1153)) ([82f1229](https://github.com/dryvist/ansible-proxmox-ai/commit/82f122936f25d0ba60cc5e587b7d5d7c431951aa))
* **llm-router:** count the gpu tier as estate in the egress assert ([#1222](https://github.com/dryvist/ansible-proxmox-ai/issues/1222)) ([f4484d7](https://github.com/dryvist/ansible-proxmox-ai/commit/f4484d78c9181082588e97b120f9d8b4e62d14a6))
* **llm-router:** derive serving endpoint from inventory ([0539ec1](https://github.com/dryvist/ansible-proxmox-ai/commit/0539ec13b2ed55f5c23abe4d54765b63a5be39e4))
* **llm-router:** derive serving endpoint from inventory ([dc23e00](https://github.com/dryvist/ansible-proxmox-ai/commit/dc23e001b05a63d985cbef8bf848331ba57cd8fb))
* **llm-router:** keep one configured auto-router ([6808a2f](https://github.com/dryvist/ansible-proxmox-ai/commit/6808a2f3634a58b2952d0def2edbe18911f3ac8b))
* **llm-router:** keep one configured auto-router ([afb9d61](https://github.com/dryvist/ansible-proxmox-ai/commit/afb9d615379d96c5418f66ceaa247ca4d528ef96))
* **llm-router:** load scope inputs for generated inventory ([dd071d5](https://github.com/dryvist/ansible-proxmox-ai/commit/dd071d5a51c3a964c8dfb6105ddbb5143ef14b88))
* **llm-router:** load scope inputs for generated inventory ([0346dfb](https://github.com/dryvist/ansible-proxmox-ai/commit/0346dfb1df3cb37c42673dafe1b11112524d91ce))
* **llm-router:** park mapped server swap models ([1f8ca18](https://github.com/dryvist/ansible-proxmox-ai/commit/1f8ca1811513aebd74994afa2227951d14c18692))
* **llm-router:** pin prisma to 0.11.0 for litellm 1.104.0 ([c95c61d](https://github.com/dryvist/ansible-proxmox-ai/commit/c95c61de2a3f3f0bbfa6c8ecca775a8c96208b23))
* **llm-router:** pin prisma to 0.11.0 for litellm 1.104.0 ([532db17](https://github.com/dryvist/ansible-proxmox-ai/commit/532db1758ae9f65f3bfdb113f83b4eaa132e72c2))
* **llm-router:** preserve medium-a admission limit ([ac80d6a](https://github.com/dryvist/ansible-proxmox-ai/commit/ac80d6aed7706709d7057e4f71b2df4163d1475d))
* **llm-router:** reconcile seeded key policy and alert routing ([761cae4](https://github.com/dryvist/ansible-proxmox-ai/commit/761cae4fbc91dacd95344ac934b4382d25f213bd))
* **llm-router:** reinstall prisma when a stale generated client breaks import ([#1227](https://github.com/dryvist/ansible-proxmox-ai/issues/1227)) ([624e588](https://github.com/dryvist/ansible-proxmox-ai/commit/624e588798147cb1e447c580201ee46cdb36eb5c))
* **llm-router:** scope role-map contract ([bcb774c](https://github.com/dryvist/ansible-proxmox-ai/commit/bcb774c6f1a941ab9b42218f535eb7de72f1fa3d))
* **llm-router:** send each Hermes agent the bearer for its identity ([#1234](https://github.com/dryvist/ansible-proxmox-ai/issues/1234)) ([03d70a6](https://github.com/dryvist/ansible-proxmox-ai/commit/03d70a6c81f6d1a9a7aaa82365753eb94a5fbe9b))
* **llm-router:** tolerate incomplete rendered rows ([11cfe75](https://github.com/dryvist/ansible-proxmox-ai/commit/11cfe754326a429efc37140a12e56067a0466719))
* **llm-serving:** derive model-store profile validation from registry ([5e89879](https://github.com/dryvist/ansible-proxmox-ai/commit/5e8987953e6a328dd1e9b0c15af0b4823a657d1c))
* **model-registry:** keep the primary model enabled ([a9e331a](https://github.com/dryvist/ansible-proxmox-ai/commit/a9e331acb0780cb596a434418f482fa8f0385697))
* **model-registry:** restore hermes-cloud-openrouter routes the contract requires ([4631477](https://github.com/dryvist/ansible-proxmox-ai/commit/4631477da40d8cd61d909525a44b03a8207eaee5))
* **model-registry:** retain unproven successors ([6b9b3cb](https://github.com/dryvist/ansible-proxmox-ai/commit/6b9b3cb9eef7e7b6020aa347a1bb02ee8761d394))
* **model-registry:** retire superseded cloud aliases ([dc62dbf](https://github.com/dryvist/ansible-proxmox-ai/commit/dc62dbfbf87d8f16328bce4d200898461c701a2c))
* **model-registry:** retire superseded models ([42427fa](https://github.com/dryvist/ansible-proxmox-ai/commit/42427faf9316301654b618eb7af70da595be5bad))
* **model-registry:** route hermes-cloud-openrouter to current-generation models ([b1418a6](https://github.com/dryvist/ansible-proxmox-ai/commit/b1418a6219625bf103159d3d0e9b904d724ccb36))
* **model-registry:** trim Qwen facts below token limit ([da95c29](https://github.com/dryvist/ansible-proxmox-ai/commit/da95c29bae3fc98aae6999e359e34a3682b1e410))
* **model-store:** derive seed profile coverage from registry ([9468f75](https://github.com/dryvist/ansible-proxmox-ai/commit/9468f75ab5ac62aa0288e726ea3f72a673c4aa86))
* **openbao_secrets:** run the endpoint health probe in check mode ([#1225](https://github.com/dryvist/ansible-proxmox-ai/issues/1225)) ([18853fd](https://github.com/dryvist/ansible-proxmox-ai/commit/18853fddb48fc000deaf0ccbd209a6ad629777d7))
* **router:** project registry ZDR in provider config ([#1208](https://github.com/dryvist/ansible-proxmox-ai/issues/1208)) ([b4302d9](https://github.com/dryvist/ansible-proxmox-ai/commit/b4302d9e1131e2f0910ef98384b5f5d418f7b26d))
* seed one benchmark router key ([802fbe5](https://github.com/dryvist/ansible-proxmox-ai/commit/802fbe554a8ad122f6673360762b813963c080b8))
* seed one benchmark router key ([a79afca](https://github.com/dryvist/ansible-proxmox-ai/commit/a79afcad45cfe6cca2b186ec82a82dcc567ba6de))
* source router keys from shared catalog ([#1175](https://github.com/dryvist/ansible-proxmox-ai/issues/1175)) ([55d7db3](https://github.com/dryvist/ansible-proxmox-ai/commit/55d7db30af4ffd3ebfbf6003c8b20c43bc4dd24b))
* **test:** follow the router subagent helper in the alias contract ([#1221](https://github.com/dryvist/ansible-proxmox-ai/issues/1221)) ([b620bb2](https://github.com/dryvist/ansible-proxmox-ai/commit/b620bb21fbc2029cd0b285b1e2a4daff07e80912))
* **vllm:** restore medium-a concurrency and sweep cells ([#1173](https://github.com/dryvist/ansible-proxmox-ai/issues/1173)) ([812234a](https://github.com/dryvist/ansible-proxmox-ai/commit/812234a6681438e292d4f9a97823ff43fe7d2de6))


### Performance

* **llm-router:** resolve the primary serving model without the alias map ([#1233](https://github.com/dryvist/ansible-proxmox-ai/issues/1233)) ([4ac2d74](https://github.com/dryvist/ansible-proxmox-ai/commit/4ac2d74081d3bced9f9c8d17289a768ce1bb8f87))


### Miscellaneous

* release 1.0.0 ([9162688](https://github.com/dryvist/ansible-proxmox-ai/commit/9162688d8b0c224e7502f2d39382d8caf0892e0e))

## [0.69.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.68.0...v0.69.0) (2026-10-07)


### Features

* **llm_gpu_serving:** serve and download into the local cache when no model origin is declared ([#1135](https://github.com/dryvist/ansible-proxmox-ai/issues/1135)) ([8e2c3b1](https://github.com/dryvist/ansible-proxmox-ai/commit/8e2c3b144d1031f09f276e331c4929673476a303))
* **llm_gpu_serving:** serve profiles on the GPU guest group ([#1126](https://github.com/dryvist/ansible-proxmox-ai/issues/1126)) ([faba4fa](https://github.com/dryvist/ansible-proxmox-ai/commit/faba4faf702c63dac3a94b43cf89e324d97814ab))
* **llm_router:** create the JWT mapping unique index before the schema push ([#1137](https://github.com/dryvist/ansible-proxmox-ai/issues/1137)) ([55d391a](https://github.com/dryvist/ansible-proxmox-ai/commit/55d391a0fd7b0f9714e20819e2e296073531f06a))
* **llm_router:** render the Slack MCP server only when its token resolves ([#1130](https://github.com/dryvist/ansible-proxmox-ai/issues/1130)) ([01d1e17](https://github.com/dryvist/ansible-proxmox-ai/commit/01d1e1772b29c56633446582dfa5599c85e18f5e))
* **llm_router:** send LiteLLM traces to Langfuse ([#1131](https://github.com/dryvist/ansible-proxmox-ai/issues/1131)) ([fc74066](https://github.com/dryvist/ansible-proxmox-ai/commit/fc740661314fc1bd4a0b2fde338f6c9b019b3acb))
* **llm-models:** add Qwen3.8-27B Q4_K_M and Q8_0 artifacts, serve Q4_K_M on medium-b ([#1145](https://github.com/dryvist/ansible-proxmox-ai/issues/1145)) ([fbec2f4](https://github.com/dryvist/ansible-proxmox-ai/commit/fbec2f4021c9fd92c194201d3922c1b8ffad8697))


### Bug Fixes

* **llm_gpu_serving:** accept the uv-installed hf CLI symlink in cache sync ([#1141](https://github.com/dryvist/ansible-proxmox-ai/issues/1141)) ([39ea327](https://github.com/dryvist/ansible-proxmox-ai/commit/39ea3275e5b005ce0ecf40a8508d222b4e563e6c))
* **llm_gpu_serving:** install the llama.cpp CUDA binary with its runtime archive ([#1140](https://github.com/dryvist/ansible-proxmox-ai/issues/1140)) ([4a5b7a1](https://github.com/dryvist/ansible-proxmox-ai/commit/4a5b7a1563edc5df2832ce0eb4806b3b2dfaf53b))
* **llm_gpu_serving:** install vLLM and b12x in one resolver run ([#1138](https://github.com/dryvist/ansible-proxmox-ai/issues/1138)) ([3e15e7d](https://github.com/dryvist/ansible-proxmox-ai/commit/3e15e7dca162aa019d140ce23827833cda7fe223))
* **llm_gpu_serving:** let a profile switch clear its own server before downloading ([714b623](https://github.com/dryvist/ansible-proxmox-ai/commit/714b623a93c387717571764e504ef4bf04dc2936))
* **llm_gpu_serving:** let a profile switch clear its own server before downloading ([fbf3d19](https://github.com/dryvist/ansible-proxmox-ai/commit/fbf3d192a8c073f4d3aa1d43635f49e17db6f519))
* **llm_gpu_serving:** let vLLM read NVFP4 quantization and select llama.cpp CUDA 13.x ([#1144](https://github.com/dryvist/ansible-proxmox-ai/issues/1144)) ([678166b](https://github.com/dryvist/ansible-proxmox-ai/commit/678166bb10586c686d086b0a4624cb32171e0190))
* **llm_gpu_serving:** replace a running llama-server binary on reinstall ([#1146](https://github.com/dryvist/ansible-proxmox-ai/issues/1146)) ([5c7fd71](https://github.com/dryvist/ansible-proxmox-ai/commit/5c7fd7135f7e37cd35dce8aa8b7314455773ea1f))
* **llm_gpu_serving:** wait for a first start and show the journal on health failure ([#1143](https://github.com/dryvist/ansible-proxmox-ai/issues/1143)) ([c685407](https://github.com/dryvist/ansible-proxmox-ai/commit/c685407cb55f9aa72220f76148d2b580271c0649))
* **llm_router:** give zdr_only keys the private ZDR model scope ([#1132](https://github.com/dryvist/ansible-proxmox-ai/issues/1132)) ([179e482](https://github.com/dryvist/ansible-proxmox-ai/commit/179e4824eea406a53f239fb44287c8a273b8e27c))
* **llm_router:** install the Postgres driver the migration lock imports ([#1139](https://github.com/dryvist/ansible-proxmox-ai/issues/1139)) ([71b5e22](https://github.com/dryvist/ansible-proxmox-ai/commit/71b5e229a115e282fa788b4dc7353ec83f231554))
* **llm_router:** keep the router entry point in Hermes profile keys ([#1133](https://github.com/dryvist/ansible-proxmox-ai/issues/1133)) ([d526dbc](https://github.com/dryvist/ansible-proxmox-ai/commit/d526dbc1773b811dbbfac42ae37f6a7d6c8e13cf))
* **llm_router:** read UI settings values by key in drift check ([be37eaf](https://github.com/dryvist/ansible-proxmox-ai/commit/be37eaf7989cc106f497aefd0525be690c92469b))
* **llm_router:** read UI settings values by key in drift check ([e9289b0](https://github.com/dryvist/ansible-proxmox-ai/commit/e9289b07f9766b48479efbb1a9c4d26f4489d249))
* **llm_router:** show redacted Prisma output when the schema push fails ([#1136](https://github.com/dryvist/ansible-proxmox-ai/issues/1136)) ([d763cff](https://github.com/dryvist/ansible-proxmox-ai/commit/d763cffed587c54b8792fdc682ffc6b3b19f1025))
* **llm-model-campaign:** run controller-side tasks without privilege escalation ([#1149](https://github.com/dryvist/ansible-proxmox-ai/issues/1149)) ([f96d592](https://github.com/dryvist/ansible-proxmox-ai/commit/f96d5923dffaa72c78be37de39569f9d3e3bfc42))
* **llm-router:** read key-list pages through page['keys'] in drift check ([#1142](https://github.com/dryvist/ansible-proxmox-ai/issues/1142)) ([e47315a](https://github.com/dryvist/ansible-proxmox-ai/commit/e47315a2233d04d0614302a699649901e2134e61))

## [0.68.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.67.0...v0.68.0) (2026-10-06)


### Features

* **ai-runner:** support Codex xhigh jobs ([d1a03d3](https://github.com/dryvist/ansible-proxmox-ai/commit/d1a03d301d28646c9b7f1ec5821c433dba9957fc))
* **ansible-proxmox-ai:** seed registry-driven model store ([#1120](https://github.com/dryvist/ansible-proxmox-ai/issues/1120)) ([aa7c7f6](https://github.com/dryvist/ansible-proxmox-ai/commit/aa7c7f6a1ce7ff8b0837a1d60f84f2dce0f237fc))
* **hermes_agent:** add per-instance GitHub and router boundaries ([3ab4da3](https://github.com/dryvist/ansible-proxmox-ai/commit/3ab4da39d64f5296aac393bc1972595aca56c5bd))
* **hermes_agent:** support multiple instances ([5751a31](https://github.com/dryvist/ansible-proxmox-ai/commit/5751a31cdf8ff5b55e1780bfb37181d3968748ba))
* **llm_gpu_serving:** declare and enforce a per-profile serving floor ([#1124](https://github.com/dryvist/ansible-proxmox-ai/issues/1124)) ([1f71eb8](https://github.com/dryvist/ansible-proxmox-ai/commit/1f71eb8330a51c2c7b947c23c6231b6fba95dd3c))
* **llm_gpu_serving:** render every profile through a llama.cpp engine path ([#1123](https://github.com/dryvist/ansible-proxmox-ai/issues/1123)) ([abd4a0e](https://github.com/dryvist/ansible-proxmox-ai/commit/abd4a0e437400b77685b4ee46b68725c8bcaac3f))
* **llm_router:** retry a 429 on the names the Hermes agents call ([#1121](https://github.com/dryvist/ansible-proxmox-ai/issues/1121)) ([a44021d](https://github.com/dryvist/ansible-proxmox-ai/commit/a44021d253c550b908fb50d43704723067192037))
* **llm-router:** register a read-only virtual key for the dashboard profile tile ([#1125](https://github.com/dryvist/ansible-proxmox-ai/issues/1125)) ([7df3186](https://github.com/dryvist/ansible-proxmox-ai/commit/7df3186fe8c490ae55a2133ef3622b21c8a76573))
* **llm-router:** tag deployments for local token telemetry ([#1103](https://github.com/dryvist/ansible-proxmox-ai/issues/1103)) ([6a7af9c](https://github.com/dryvist/ansible-proxmox-ai/commit/6a7af9c5e8df4fbf1684fc7159d845d2471ba651))
* **llm:** pass campaign dimensions to the converter, admit EvalScope ([#1122](https://github.com/dryvist/ansible-proxmox-ai/issues/1122)) ([f75ef76](https://github.com/dryvist/ansible-proxmox-ai/commit/f75ef76287ca5ea0a535aa814f3585f46db70808))
* **llm:** route Hermes through the local profile alias ([#1108](https://github.com/dryvist/ansible-proxmox-ai/issues/1108)) ([f8a79f4](https://github.com/dryvist/ansible-proxmox-ai/commit/f8a79f48ad157b269400bc6fcd97d6f736f47e2b))
* **router:** derive model limits from shared catalog ([df3750e](https://github.com/dryvist/ansible-proxmox-ai/commit/df3750efa7c8deee2708cf298de8dffa6e51e925))


### Bug Fixes

* assert projected catalog limits ([eca99e4](https://github.com/dryvist/ansible-proxmox-ai/commit/eca99e4f7cefa4bc1f571ec6d7993c2fc3fcc612))
* defer disabled profiles to the catalog gate ([3300d78](https://github.com/dryvist/ansible-proxmox-ai/commit/3300d786087727dd912041903a1cd00826d021d4))
* **hermes_agent:** scope private credential fallbacks and keep tag retention ([fd1b2cc](https://github.com/dryvist/ansible-proxmox-ai/commit/fd1b2ccfe15288d429021e383322456fc792b3e7))
* **hermes_agent:** scope profiles to the instance identity ([1066904](https://github.com/dryvist/ansible-proxmox-ai/commit/1066904fda7168a73bac35eaa12aad31450498e6))
* **hermes_agent:** split instance boundary configuration ([112b535](https://github.com/dryvist/ansible-proxmox-ai/commit/112b5356e33c2d5cad4d2ba02e8daeafcb6618be))
* **hermes:** use short-lived auth for issue jobs ([9af97ce](https://github.com/dryvist/ansible-proxmox-ai/commit/9af97ce39850685931a4582e02d54aa6cf974eed))
* **hermes:** use short-lived auth for issue jobs ([5b93001](https://github.com/dryvist/ansible-proxmox-ai/commit/5b930018ec755c9c1bdd60fae6ce87d228bf28d9))
* **llm_router:** apply the vllm tier switch to the whole tier ([#1118](https://github.com/dryvist/ansible-proxmox-ai/issues/1118)) ([4e59acc](https://github.com/dryvist/ansible-proxmox-ai/commit/4e59acc180c7001db6a7537e4d66a840e0f8e66a))
* **llm_router:** preserve Hermes private render contract ([e0d0386](https://github.com/dryvist/ansible-proxmox-ai/commit/e0d0386514377d09f6de4d4301682fd4108821cc))
* **llm_router:** share the telemetry-aware deployment tag macro ([b52d097](https://github.com/dryvist/ansible-proxmox-ai/commit/b52d097416ab29e4cdae4fb6833367116a855b30))
* **llm-models:** order OpenRouter Hermes members by input price ([2c6b8df](https://github.com/dryvist/ansible-proxmox-ai/commit/2c6b8df53871c1b3f43e74e93649b4c17d951070))
* skip disabled catalog candidates ([d30a934](https://github.com/dryvist/ansible-proxmox-ai/commit/d30a9348b14afe01cfd5e080d597bc675d0dbba4))

## [0.67.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.66.0...v0.67.0) (2026-10-05)


### Features

* **llm_gpu_serving:** install hf CLI in model cache ([41c4d35](https://github.com/dryvist/ansible-proxmox-ai/commit/41c4d356b151495c78951ca377d348631cdcd5cf))
* **llm-router:** expose Zammad and Slack MCP tools ([#1101](https://github.com/dryvist/ansible-proxmox-ai/issues/1101)) ([e936345](https://github.com/dryvist/ansible-proxmox-ai/commit/e936345ac972c3f8a12baf7050383d8e85938d3b))
* **llm:** add Pro6000 local model aliases ([#1105](https://github.com/dryvist/ansible-proxmox-ai/issues/1105)) ([8f7d06e](https://github.com/dryvist/ansible-proxmox-ai/commit/8f7d06e880425f5ee9676ca940c90d33a619dd49))
* **llm:** add registry-driven benchmark campaigns ([f860e9c](https://github.com/dryvist/ansible-proxmox-ai/commit/f860e9c5f62f00a7aac6d89a329fd4b24d186c51))
* **memory:** scope MCP access ([#1112](https://github.com/dryvist/ansible-proxmox-ai/issues/1112)) ([7d3a44d](https://github.com/dryvist/ansible-proxmox-ai/commit/7d3a44d967887d1b6b90c61dccfdeaa6c1bef199))


### Bug Fixes

* **hermes_agent:** enable current-query Hindsight recall ([#1099](https://github.com/dryvist/ansible-proxmox-ai/issues/1099)) ([1365feb](https://github.com/dryvist/ansible-proxmox-ai/commit/1365feb6b95a5cf6e8c331ac00e2186ec20f9afc))
* **hermes-agent:** declare custom router provider ([#1113](https://github.com/dryvist/ansible-proxmox-ai/issues/1113)) ([c2a2989](https://github.com/dryvist/ansible-proxmox-ai/commit/c2a2989e8d4bbf325d08dd5c5972ae79861cbc06))
* **hermes:** return partial goal-mode result at budget ([#1111](https://github.com/dryvist/ansible-proxmox-ai/issues/1111)) ([74b3a94](https://github.com/dryvist/ansible-proxmox-ai/commit/74b3a940ba76a25830b571315e314b36a7774e67))
* **openbao_secrets:** gate optional benchmark path ([#1114](https://github.com/dryvist/ansible-proxmox-ai/issues/1114)) ([71b1433](https://github.com/dryvist/ansible-proxmox-ai/commit/71b1433ac05e80b8ad358904c8011fc6a64c465b))
* **release:** publish registry assets from drafts ([#1097](https://github.com/dryvist/ansible-proxmox-ai/issues/1097)) ([b9848b2](https://github.com/dryvist/ansible-proxmox-ai/commit/b9848b291830c8de5196aa05eff31aed28c1f3c5))

## [0.66.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.65.0...v0.66.0) (2026-10-05)


### Features

* **llm-router:** add Pro6000 GPU tier, inactive until host serves ([fc918e2](https://github.com/dryvist/ansible-proxmox-ai/commit/fc918e2bff1166a7e26c4c67dba23dc981911a96))

## [0.65.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.64.2...v0.65.0) (2026-10-05)


### Features

* **llm-router:** report UI drift without overwriting ([#1078](https://github.com/dryvist/ansible-proxmox-ai/issues/1078)) ([7e4834d](https://github.com/dryvist/ansible-proxmox-ai/commit/7e4834d02d6a9599e23498ac654aa1bec034e2be))


### Bug Fixes

* **hermes_agent:** expose Hindsight operation failures ([#1081](https://github.com/dryvist/ansible-proxmox-ai/issues/1081)) ([d388199](https://github.com/dryvist/ansible-proxmox-ai/commit/d388199f5f19d6d6879477e916fd039b46e5f657))
* **hermes_agent:** serialize innovation log appends ([#1082](https://github.com/dryvist/ansible-proxmox-ai/issues/1082)) ([e5e5e63](https://github.com/dryvist/ansible-proxmox-ai/commit/e5e5e631541b77fd3348aa2d97389367b56509a4))
* **hermes:** read agent-specific Slack settings ([#1076](https://github.com/dryvist/ansible-proxmox-ai/issues/1076)) ([a472bec](https://github.com/dryvist/ansible-proxmox-ai/commit/a472bece2a629ffcb7af83bf96df3a9d7c4e0553))
* **llm_router:** source limits from catalog ([#1084](https://github.com/dryvist/ansible-proxmox-ai/issues/1084)) ([57a2490](https://github.com/dryvist/ansible-proxmox-ai/commit/57a2490773c78f524b25269635c14c0b47f31349))
* **llm-router:** bound readiness probes ([#1087](https://github.com/dryvist/ansible-proxmox-ai/issues/1087)) ([07cf6d4](https://github.com/dryvist/ansible-proxmox-ai/commit/07cf6d40618b4e5734bc1f66aff74f007839dd40))
* use the homelab Cribl catalog for agent guests ([#1077](https://github.com/dryvist/ansible-proxmox-ai/issues/1077)) ([3431f1a](https://github.com/dryvist/ansible-proxmox-ai/commit/3431f1a15dab4db57f97aa936a5e36d4c7584bdc))

## [0.64.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.64.1...v0.64.2) (2026-10-04)


### Bug Fixes

* **hermes_agent:** require terminal Kanban outcomes ([e3cd3d6](https://github.com/dryvist/ansible-proxmox-ai/commit/e3cd3d64c08147b82c5e21a63114f203619680be))
* **hermes_agent:** require terminal Kanban outcomes ([26b90ee](https://github.com/dryvist/ansible-proxmox-ai/commit/26b90ee1b6600b050ef494c94ec99af4278c4483))

## [0.64.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.64.0...v0.64.1) (2026-10-04)


### Bug Fixes

* **hermes_agent:** require Slack connection settings ([cc506f4](https://github.com/dryvist/ansible-proxmox-ai/commit/cc506f41cb99e22640b94a297dbb614ff5ac5e22))
* **hermes_agent:** require Slack connection settings ([c547fb5](https://github.com/dryvist/ansible-proxmox-ai/commit/c547fb5847eb9995fc3f763dd51e18718c0dfafa))

## [0.64.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.63.0...v0.64.0) (2026-10-04)


### Features

* **hermes_agent:** add daily release-watch cron ([#1040](https://github.com/dryvist/ansible-proxmox-ai/issues/1040)) ([1c68333](https://github.com/dryvist/ansible-proxmox-ai/commit/1c68333ef7c095c31107ad41ac916c9eeffe233c))
* **hermes_agent:** post every Slack output to the agent's home channel ([#1037](https://github.com/dryvist/ansible-proxmox-ai/issues/1037)) ([2cf158d](https://github.com/dryvist/ansible-proxmox-ai/commit/2cf158df774e56b589c30d94b2164d5bbc6e7f32))
* **hindsight:** require API keys for service clients ([#1046](https://github.com/dryvist/ansible-proxmox-ai/issues/1046)) ([db0a512](https://github.com/dryvist/ansible-proxmox-ai/commit/db0a512daa71d49b92ee13361c0bd40f99d48ec9))
* **llm_router:** add Chat UI drift baseline ([#1054](https://github.com/dryvist/ansible-proxmox-ai/issues/1054)) ([e0ec451](https://github.com/dryvist/ansible-proxmox-ai/commit/e0ec451a251129778620d30af99c3be7fa78491b))


### Performance

* **llm_router:** cache assertion projections ([#1055](https://github.com/dryvist/ansible-proxmox-ai/issues/1055)) ([3cfb4d6](https://github.com/dryvist/ansible-proxmox-ai/commit/3cfb4d65f92f4ad7c3878b069e332658b33e118f))

## [0.63.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.62.0...v0.63.0) (2026-10-04)


### Features

* **llm_router:** back every Redis-capable feature with the shared store ([98743a6](https://github.com/dryvist/ansible-proxmox-ai/commit/98743a609642b2f682d980cc734cd5e5aee0b40e))


### Bug Fixes

* **llm_router:** remove the subagent lock callback ([d75aaf3](https://github.com/dryvist/ansible-proxmox-ai/commit/d75aaf30bf43bdf388600950ec785e217e169b0b))
* **llm_router:** remove the subagent lock callback ([f81c542](https://github.com/dryvist/ansible-proxmox-ai/commit/f81c5424487643ad64669b4ac71b906ab49e28be))

## [0.62.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.61.0...v0.62.0) (2026-10-04)


### Features

* **hermes_agent:** select dedicated domain inputs ([#1030](https://github.com/dryvist/ansible-proxmox-ai/issues/1030)) ([34cf1d7](https://github.com/dryvist/ansible-proxmox-ai/commit/34cf1d728bf5fd96ea5bb4d1e66ed69faecbd263))
* **llm_router:** make Authelia SSO the only admin UI sign-in ([b7b1eb6](https://github.com/dryvist/ansible-proxmox-ai/commit/b7b1eb6e527536fd87a15131cab9bf63fcfad0b8))
* **llm_router:** make Authelia SSO the only admin UI sign-in ([0b295cf](https://github.com/dryvist/ansible-proxmox-ai/commit/0b295cfbd875f9ba8c304b5c445175dd9caaf620))
* **qdrant_docker:** single-source API key, JWT RBAC and untrusted-tier collections ([4d62180](https://github.com/dryvist/ansible-proxmox-ai/commit/4d621808ea3730c2d0ce3195e0830af10c92f237))
* **qdrant_docker:** single-source API key, JWT RBAC and untrusted-tier collections ([6ba2055](https://github.com/dryvist/ansible-proxmox-ai/commit/6ba2055a0f85eab04986e6af7e9d5ab4ed049514))


### Bug Fixes

* **agentgateway_docker:** drop the hindsight route and serve memory read-only ([4cc352d](https://github.com/dryvist/ansible-proxmox-ai/commit/4cc352d9cba60b8d60a2ba1a4678a42d11dae3ba))
* **agentgateway_docker:** drop the hindsight route and serve memory read-only ([e96193e](https://github.com/dryvist/ansible-proxmox-ai/commit/e96193e987fa474bffb73f27e3c401bb46273e9c))
* **hindsight_docker:** bound base-scope LLM concurrency and retries ([#1034](https://github.com/dryvist/ansible-proxmox-ai/issues/1034)) ([d5bde77](https://github.com/dryvist/ansible-proxmox-ai/commit/d5bde7743e3073212db6caf715d726653b986f55))
* **llm_router:** drop per-deployment budget on the OpenRouter paid rung ([758bed0](https://github.com/dryvist/ansible-proxmox-ai/commit/758bed0c29d9a4ff6219b26a8f065be2c82aec81))
* **llm_router:** drop per-deployment budget on the OpenRouter paid rung ([c09333a](https://github.com/dryvist/ansible-proxmox-ai/commit/c09333a0de3db201a0dad1bb16ff473cbeee1364))
* **llm_router:** keep the judge role local only with thinking off ([#1033](https://github.com/dryvist/ansible-proxmox-ai/issues/1033)) ([8d0d8c9](https://github.com/dryvist/ansible-proxmox-ai/commit/8d0d8c9f0c74087dbd916184025e90c674ecdcfc))
* **qdrant_docker:** apply pending restarts before the health check ([567c5f5](https://github.com/dryvist/ansible-proxmox-ai/commit/567c5f528ea750f4b7f033827dcd28b33dcdc76c))
* **qdrant_docker:** gate JWT RBAC and untrusted collections behind an opt-in flag ([#1036](https://github.com/dryvist/ansible-proxmox-ai/issues/1036)) ([0cc0564](https://github.com/dryvist/ansible-proxmox-ai/commit/0cc056494368a48e7b9bb6edb5360aefdb8c1ca7))

## [0.61.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.60.0...v0.61.0) (2026-10-03)


### Features

* **hermes_agent:** reply in Slack threads and continue cron runs in their threads ([96bc919](https://github.com/dryvist/ansible-proxmox-ai/commit/96bc919fb8e2bc287eefd778a05ea88947ae0c50))
* **hermes_agent:** reply in Slack threads and continue cron runs in their threads ([35cbe2a](https://github.com/dryvist/ansible-proxmox-ai/commit/35cbe2a613f664f31dc3899560837b803ff4adf5))


### Bug Fixes

* **llm_router:** grant the workstation key the judge role ([2833878](https://github.com/dryvist/ansible-proxmox-ai/commit/2833878bddc6eb26f68e81fbe568da75cfb350c6))
* **llm_router:** grant the workstation key the judge role ([11d96c6](https://github.com/dryvist/ansible-proxmox-ai/commit/11d96c69b516355a07a7a533353b058aed99717a))

## [0.60.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.59.2...v0.60.0) (2026-10-03)


### Features

* **hermes_agent:** add pr-reconcile and repo-crawl crons ([#1006](https://github.com/dryvist/ansible-proxmox-ai/issues/1006)) ([f11e4c2](https://github.com/dryvist/ansible-proxmox-ai/commit/f11e4c2042279edc2c0d2052fb92b722218ab71d))
* **hermes_agent:** serve the public github route from its own gateway ([#1019](https://github.com/dryvist/ansible-proxmox-ai/issues/1019)) ([ff03cc2](https://github.com/dryvist/ansible-proxmox-ai/commit/ff03cc277667a0b97e12bc4d1826f2a67fcd5c35))


### Bug Fixes

* **hermes_agent:** load the review skill on the github routes and gate private PR review on credentials ([#1018](https://github.com/dryvist/ansible-proxmox-ai/issues/1018)) ([e370047](https://github.com/dryvist/ansible-proxmox-ai/commit/e37004787105af9e7821d4dba5e0a2c81087aca4))
* **llm_router:** let consumer seeding run without the rolling converge ([#1017](https://github.com/dryvist/ansible-proxmox-ai/issues/1017)) ([e45840a](https://github.com/dryvist/ansible-proxmox-ai/commit/e45840a036fbf277c3cb2efefaed4fa86006b177))

## [0.59.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.59.1...v0.59.2) (2026-10-03)


### Bug Fixes

* **llm_router:** overflow judge role onto its 4080 rung when studio is busy ([#1011](https://github.com/dryvist/ansible-proxmox-ai/issues/1011)) ([58402df](https://github.com/dryvist/ansible-proxmox-ai/commit/58402df46dcc453393bbd89b90712b40b162d542))

## [0.59.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.59.0...v0.59.1) (2026-10-03)


### Bug Fixes

* **hermes_agent:** pin hermes-agent to v2026.9.11 and hold Renovate bumps ([e2b0fe6](https://github.com/dryvist/ansible-proxmox-ai/commit/e2b0fe608bc83c85411581d007f733e59743c5c4))
* **hermes_agent:** pin hermes-agent to v2026.9.11 and hold Renovate bumps ([b07270a](https://github.com/dryvist/ansible-proxmox-ai/commit/b07270a466cdb566cc15b8ce79921ddae8e09e5a))

## [0.59.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.58.0...v0.59.0) (2026-10-02)


### Features

* **hermes_agent:** demo-pulse and splunk-license crons; mute flapping watchdog jobs ([#961](https://github.com/dryvist/ansible-proxmox-ai/issues/961)) ([ca07d86](https://github.com/dryvist/ansible-proxmox-ai/commit/ca07d864a289a3fc24e45e910892a029d82ded93))
* **llm_router:** add a zdr_only key option and the litellm-local-workstation key ([#959](https://github.com/dryvist/ansible-proxmox-ai/issues/959)) ([433929d](https://github.com/dryvist/ansible-proxmox-ai/commit/433929db27d8fab4dbfc5d4da4d990b356ad94d3))


### Bug Fixes

* **agentgateway:** healthcheck the memory MCP sidecar and order the gateway after it ([#981](https://github.com/dryvist/ansible-proxmox-ai/issues/981)) ([5807331](https://github.com/dryvist/ansible-proxmox-ai/commit/5807331ee966697164b691fa845d70d4c7e6fac5))
* **ci:** authenticate installer checksum fetches ([#987](https://github.com/dryvist/ansible-proxmox-ai/issues/987)) ([fe26d87](https://github.com/dryvist/ansible-proxmox-ai/commit/fe26d87a2900e68106694d12c779456ec553c403))
* **hermes_agent:** accept the two-stream transport tuple in the Splunk scripts ([#971](https://github.com/dryvist/ansible-proxmox-ai/issues/971)) ([b90b57c](https://github.com/dryvist/ansible-proxmox-ai/commit/b90b57cd37d54ca6e848e716f53b048e2013d294))
* **hermes_agent:** hand the Splunk scripts' bearer header to the mcp 2.x transport through an httpx client ([#968](https://github.com/dryvist/ansible-proxmox-ai/issues/968)) ([a44900b](https://github.com/dryvist/ansible-proxmox-ai/commit/a44900b98471741ef4418267b513044a76a19870))
* **hermes_agent:** keep the Splunk MCP row limit within the tool maximum ([7f128c5](https://github.com/dryvist/ansible-proxmox-ai/commit/7f128c5448bb64b7407bbd4a146380b62498a0b4))
* **hermes_agent:** keep the Splunk MCP row limit within the tool maximum ([853311b](https://github.com/dryvist/ansible-proxmox-ai/commit/853311bd204b0d5d0932879b4311a3766a630b49))
* **hermes_agent:** pause disabled crons inside their own profile home ([4c4cb69](https://github.com/dryvist/ansible-proxmox-ai/commit/4c4cb69f52e000607ce77cf7e7f6f14510eadd82))
* **hermes_agent:** pause disabled crons inside their own profile home ([ca1a34c](https://github.com/dryvist/ansible-proxmox-ai/commit/ca1a34ceaf67602670c31f81e93003ba3852a9c3))
* **hermes_agent:** pause eight direct crons that exceed the wall clock ([72aac18](https://github.com/dryvist/ansible-proxmox-ai/commit/72aac18e88da3a8c47a57004849a9e0a90ba3807))
* **hermes_agent:** pause eight direct crons that exceed the wall clock ([0c4bf59](https://github.com/dryvist/ansible-proxmox-ai/commit/0c4bf59dc965b08d9a4b112a6badfe558ef412a4))
* **hermes_agent:** pause every direct cron declared disabled ([9c58ca3](https://github.com/dryvist/ansible-proxmox-ai/commit/9c58ca363241f568cf30f0e6b1d05024ea6b9f2c))
* **hermes_agent:** read mcp 2.x snake_case fields on the Splunk tool results ([2476414](https://github.com/dryvist/ansible-proxmox-ai/commit/247641469165e605b566eac217d044b23b2d6313))
* **hermes_agent:** read mcp 2.x snake_case fields on the Splunk tool results ([1001d95](https://github.com/dryvist/ansible-proxmox-ai/commit/1001d95d24c94574a6b3677c2ce3612b43c05e1c))
* **hermes_agent:** request the full result set from the Splunk MCP ([f3c28bf](https://github.com/dryvist/ansible-proxmox-ai/commit/f3c28bfcc02e4a44d38cd3b817acce64fdd4ffc3))
* **hermes_agent:** request the full result set from the Splunk MCP ([864bcbb](https://github.com/dryvist/ansible-proxmox-ai/commit/864bcbbf33551498625f9bd0213bb749cde4d591))
* **hermes_agent:** service pulse reads incident counts, not the ticket dump ([#969](https://github.com/dryvist/ansible-proxmox-ai/issues/969)) ([7870849](https://github.com/dryvist/ansible-proxmox-ai/commit/787084953ca01fd271787a044e7f2f0dbcce5a54))
* **hindsight_docker:** retain on the inventory-selected local model ([#963](https://github.com/dryvist/ansible-proxmox-ai/issues/963)) ([2a82df3](https://github.com/dryvist/ansible-proxmox-ai/commit/2a82df3b17593b9ee9329f6990a811c9f5212652))
* **hindsight:** retain on the interim-brain alias ([9915315](https://github.com/dryvist/ansible-proxmox-ai/commit/99153159c635b5a19b4a2cd296b0faae949cf684))
* **hindsight:** retain on the interim-brain alias ([6ad51fc](https://github.com/dryvist/ansible-proxmox-ai/commit/6ad51fc6058e3acd96628815e12df8f24943d596))
* **inventory:** give the light model an 8k context on both halves ([#970](https://github.com/dryvist/ansible-proxmox-ai/issues/970)) ([5cc9fc6](https://github.com/dryvist/ansible-proxmox-ai/commit/5cc9fc6f57fb67ed555705534d857bb40024de6f))
* **llm_router:** fail fast for every empty-fallback role, not only review-local ([#982](https://github.com/dryvist/ansible-proxmox-ai/issues/982)) ([d9a62e3](https://github.com/dryvist/ansible-proxmox-ai/commit/d9a62e364bacf1d0fe7951e351b266d008afb3a6))
* **mcp:** serve MCP protocol 2025-11-25 on the vikunja route ([225adde](https://github.com/dryvist/ansible-proxmox-ai/commit/225addea816da88ea2c2092dbf82ab26677428ff))
* **mcp:** serve MCP protocol 2025-11-25 on the vikunja route ([5debe0a](https://github.com/dryvist/ansible-proxmox-ai/commit/5debe0a55fd27d44e58cebfa012629b5f491f025))
* strip trailing blank line pre-commit flagged ([6366288](https://github.com/dryvist/ansible-proxmox-ai/commit/6366288389f76b63231d65df74710b77bdc0b056))
* **tests:** define hindsight_retain_model in the workstation-key ZDR contract test ([#988](https://github.com/dryvist/ansible-proxmox-ai/issues/988)) ([77cd3d2](https://github.com/dryvist/ansible-proxmox-ai/commit/77cd3d2779ba1b4167d38bec496c4ab54388d363))

## [0.58.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.57.1...v0.58.0) (2026-09-26)


### Features

* **hindsight_bank_dr:** nightly logical bank export + restore drill ([#940](https://github.com/dryvist/ansible-proxmox-ai/issues/940)) ([251947b](https://github.com/dryvist/ansible-proxmox-ai/commit/251947b505cf6528bae4196d1399b38ced41caf7))
* **hindsight_docker:** add 0.10.1 migration and worker lifecycle readiness ([#935](https://github.com/dryvist/ansible-proxmox-ai/issues/935)) ([be5d6c6](https://github.com/dryvist/ansible-proxmox-ai/commit/be5d6c6fcb4fb4f6af324039202a07eec29e2980))
* **llama_cpp:** serve embedder/reranker on GPU + CPU pool ([#944](https://github.com/dryvist/ansible-proxmox-ai/issues/944)) ([d43e315](https://github.com/dryvist/ansible-proxmox-ai/commit/d43e3156c5fd1aebe31ee1ee480d5dcaf88431c5))


### Bug Fixes

* **llm_router:** derive vllm prefill-window cap from the local-rung first-byte budget ([#955](https://github.com/dryvist/ansible-proxmox-ai/issues/955)) ([2f1272f](https://github.com/dryvist/ansible-proxmox-ai/commit/2f1272f01b4272d9115badd0bfc927bef95f6207))


### Performance

* **llm_router:** run consumer seeding once per converge ([#949](https://github.com/dryvist/ansible-proxmox-ai/issues/949)) ([9d053c3](https://github.com/dryvist/ansible-proxmox-ai/commit/9d053c3808497d9677e69ce08b0722f521a56377))

## [0.57.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.57.0...v0.57.1) (2026-09-26)


### Bug Fixes

* **inventory:** guard load_tofu_ssh_ready against a missing failed key ([#945](https://github.com/dryvist/ansible-proxmox-ai/issues/945)) ([0da1e97](https://github.com/dryvist/ansible-proxmox-ai/commit/0da1e9712f991b3740367d85e6b59c5aff66564e))

## [0.57.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.56.0...v0.57.0) (2026-09-26)


### Features

* **hindsight_docker:** OTLP traces + webhook env vars ([#936](https://github.com/dryvist/ansible-proxmox-ai/issues/936)) ([bb0284d](https://github.com/dryvist/ansible-proxmox-ai/commit/bb0284de2a8282dec16eadefc3f4663402f4d067))
* **inventory:** compose tofu_ssh_container with the tofu-proxmox ansible_connection field ([#934](https://github.com/dryvist/ansible-proxmox-ai/issues/934)) ([380c4c0](https://github.com/dryvist/ansible-proxmox-ai/commit/380c4c0e5de65888c4d42b24944fb5ab56a13e52))


### Bug Fixes

* **agentgateway_docker:** run the Vikunja MCP sidecar stateful ([#933](https://github.com/dryvist/ansible-proxmox-ai/issues/933)) ([4a5c251](https://github.com/dryvist/ansible-proxmox-ai/commit/4a5c2518e01bbbef0520fdc7802a15d4beaeed35))
* **ci:** raise Molecule Docker API client timeout to 300s ([187a233](https://github.com/dryvist/ansible-proxmox-ai/commit/187a23312ae4d51511e362958a8ad4b660562d10))
* **ci:** skip Molecule final destroy on ephemeral CI runner ([09f5726](https://github.com/dryvist/ansible-proxmox-ai/commit/09f572694b876e373edb5265ab74b2719f775554))
* **ci:** skip Molecule's final destroy on the ephemeral CI runner ([778d04d](https://github.com/dryvist/ansible-proxmox-ai/commit/778d04db36fa41e8aa45cb3777b51387092c4a7f))
* **llm_router:** stop hindsight route from reaching a ZDR-false model ([#937](https://github.com/dryvist/ansible-proxmox-ai/issues/937)) ([b795209](https://github.com/dryvist/ansible-proxmox-ai/commit/b79520942b247b6468529220c94ff3f9dda60939))

## [0.56.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.55.0...v0.56.0) (2026-09-24)


### Features

* **dify:** re-assert the database role password on converge ([#914](https://github.com/dryvist/ansible-proxmox-ai/issues/914)) ([7649fe4](https://github.com/dryvist/ansible-proxmox-ai/commit/7649fe484556e7df49afaebb5bdaa065d656295b))
* enable community.general.opentelemetry callback for converge tracing ([#929](https://github.com/dryvist/ansible-proxmox-ai/issues/929)) ([2494e54](https://github.com/dryvist/ansible-proxmox-ai/commit/2494e547093b46ce29a0751e8ff45071d31cf973))
* **llm_router:** scoped router keys for agentgateway, dify, llamaindex ([#911](https://github.com/dryvist/ansible-proxmox-ai/issues/911)) ([ee8683d](https://github.com/dryvist/ansible-proxmox-ai/commit/ee8683d7b592358c6f42a8c6ada09df247ad8b52))
* **openbao_secrets:** accept an operator AppRole pair as the last fallback ([#910](https://github.com/dryvist/ansible-proxmox-ai/issues/910)) ([6eef10e](https://github.com/dryvist/ansible-proxmox-ai/commit/6eef10ee5661724d39feb395666444e74802a67c))


### Bug Fixes

* **agentgateway_docker,llamaindex:** no_log on secret-rendering templates ([#920](https://github.com/dryvist/ansible-proxmox-ai/issues/920)) ([5d5fa9c](https://github.com/dryvist/ansible-proxmox-ai/commit/5d5fa9c4460dcf9bab8efed0a9a07e54d5081d83))
* **dify_docker:** re-assert the admin password on a refused console login ([#918](https://github.com/dryvist/ansible-proxmox-ai/issues/918)) ([f925344](https://github.com/dryvist/ansible-proxmox-ai/commit/f9253449666c7590c806f5ad9be7bf48020382a1))
* **hermes_agent:** bound the Browser Use verification gate with a timeout ([#919](https://github.com/dryvist/ansible-proxmox-ai/issues/919)) ([10c8c34](https://github.com/dryvist/ansible-proxmox-ai/commit/10c8c341a616ae225405c104952700916be92771))
* **hermes_agent:** normalize a stale single-branch tag fetch refspec ([#912](https://github.com/dryvist/ansible-proxmox-ai/issues/912)) ([abec5e3](https://github.com/dryvist/ansible-proxmox-ai/commit/abec5e3b22dbf259f7024ec98b14991ab1226ddf))
* **hermes_agent:** scope model-routing-review to the donna identity ([#915](https://github.com/dryvist/ansible-proxmox-ai/issues/915)) ([88a9d17](https://github.com/dryvist/ansible-proxmox-ai/commit/88a9d17004b3cc114a304c031efe21fa70f7f865))
* **hindsight_docker:** stop pointing the base model var at hermes-default ([4402a0f](https://github.com/dryvist/ansible-proxmox-ai/commit/4402a0fbfde518ce83c9140356627c6b2bb25d6b))
* **hindsight_docker:** stop pointing the base model var at hermes-default ([1a2ecb5](https://github.com/dryvist/ansible-proxmox-ai/commit/1a2ecb5a397af48d93d4e322e79424336a9a7585))
* **langfuse_docker:** disable OIDC login instead of failing when the client secret is unset ([#921](https://github.com/dryvist/ansible-proxmox-ai/issues/921)) ([fa9525e](https://github.com/dryvist/ansible-proxmox-ai/commit/fa9525eefcc20fb61dc0fefa2812968dab2d4f32))
* **llm_router:** disable the withdrawn hermes-cloud-free rung ([#908](https://github.com/dryvist/ansible-proxmox-ai/issues/908)) ([759bcac](https://github.com/dryvist/ansible-proxmox-ai/commit/759bcacc350f0fac64501873322b8be00c3422ee))
* **openbao_secrets:** resolve OPENBAO_APPROLE_&lt;domain&gt; names first ([#909](https://github.com/dryvist/ansible-proxmox-ai/issues/909)) ([bee983f](https://github.com/dryvist/ansible-proxmox-ai/commit/bee983febac6d7e0c8df85acd6ba66015d856e18))
* **openbao_secrets:** update approle test to the current task name and cover the operator-pair tier ([#917](https://github.com/dryvist/ansible-proxmox-ai/issues/917)) ([0906941](https://github.com/dryvist/ansible-proxmox-ai/commit/09069412a412da58672d35cc68db5d8e75b858bf))
* **redis:** no_log on the config-render task ([#923](https://github.com/dryvist/ansible-proxmox-ai/issues/923)) ([68bdf73](https://github.com/dryvist/ansible-proxmox-ai/commit/68bdf7326ea9c0a39082dbcebdf9363f9b6a6764))

## [0.55.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.54.0...v0.55.0) (2026-09-23)


### Features

* **hermes_agent:** add Vikunja/Zammad priority ranking to daily-summary ([#902](https://github.com/dryvist/ansible-proxmox-ai/issues/902)) ([e08e47f](https://github.com/dryvist/ansible-proxmox-ai/commit/e08e47fecb2248fe6ede4ff8a6d67d8bcfaf865d))
* **openbao_secrets:** add the opencode leaf to the local-llm domain ([#893](https://github.com/dryvist/ansible-proxmox-ai/issues/893)) ([7f677cd](https://github.com/dryvist/ansible-proxmox-ai/commit/7f677cd44b61a2daa0578f99f67fb79fa07f1f5c))


### Bug Fixes

* **agentgateway_docker:** resolve the Vikunja MCP read token field name ([14b1f8f](https://github.com/dryvist/ansible-proxmox-ai/commit/14b1f8fe78bdeaf519137b1e792af55443fd92c3))
* **agentgateway_docker:** resolve the Vikunja MCP read token's actual field name ([5218eae](https://github.com/dryvist/ansible-proxmox-ai/commit/5218eae71b91e55165a41adb502396c58f356aae))
* **ci:** raise Docker API client timeout for Molecule destroy ([#903](https://github.com/dryvist/ansible-proxmox-ai/issues/903)) ([1e071e7](https://github.com/dryvist/ansible-proxmox-ai/commit/1e071e76b5270c0cbda754d0c157f8e9ad847fe4))
* **hermes_agent:** enable user lingering for restart-safe cron dispatch ([29c0724](https://github.com/dryvist/ansible-proxmox-ai/commit/29c07248e6b30d7d94379748e383a93f64516105))
* **hermes_agent:** enable user lingering for restart-safe cron dispatch ([1db11cc](https://github.com/dryvist/ansible-proxmox-ai/commit/1db11cc133acd310e692dc3d5c239570029616ca))
* **hermes_agent:** follow the github skill's upstream category move ([#897](https://github.com/dryvist/ansible-proxmox-ai/issues/897)) ([c5bf477](https://github.com/dryvist/ansible-proxmox-ai/commit/c5bf477a3bec203508ff699cb271771ca850f8a8))
* **llm_router:** send x-opencode-session on OpenCode Go deployments ([#899](https://github.com/dryvist/ansible-proxmox-ai/issues/899)) ([55986a7](https://github.com/dryvist/ansible-proxmox-ai/commit/55986a7b8df3a33c8ffdfed113b8db859e0fb926))
* **llm_router:** stop a skipped free-route deployment from consuming an order slot ([#892](https://github.com/dryvist/ansible-proxmox-ai/issues/892)) ([5753dca](https://github.com/dryvist/ansible-proxmox-ai/commit/5753dca37fc65ae09afb0898ac31d34e9d571987))
* **openbao_secrets:** trim ai/mcp/vikunja comment under the 4000-token budget ([#905](https://github.com/dryvist/ansible-proxmox-ai/issues/905)) ([fd91667](https://github.com/dryvist/ansible-proxmox-ai/commit/fd91667d8b356c5b11711f4b1d93c15944ebc477))

## [0.54.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.53.0...v0.54.0) (2026-09-23)


### Features

* **llm_router:** add a local-only review-local role that never falls back ([#889](https://github.com/dryvist/ansible-proxmox-ai/issues/889)) ([bdabad2](https://github.com/dryvist/ansible-proxmox-ai/commit/bdabad26c0c9272cb5d6f72533ff41a273eb08bb))
* **llm_router:** register a litellm-local virtual key ([#884](https://github.com/dryvist/ansible-proxmox-ai/issues/884)) ([ce62edf](https://github.com/dryvist/ansible-proxmox-ai/commit/ce62edf127ad7a011164da3bee91225198d86b9f))
* **llm_router:** session-id deployment affinity + derived DB pool limit ([#891](https://github.com/dryvist/ansible-proxmox-ai/issues/891)) ([abd3a3d](https://github.com/dryvist/ansible-proxmox-ai/commit/abd3a3dbc2996dd809a0a2c8676598be53b2a193))


### Bug Fixes

* **hermes_agent:** fetch the release-tag checkout by explicit refspec ([#885](https://github.com/dryvist/ansible-proxmox-ai/issues/885)) ([30117a8](https://github.com/dryvist/ansible-proxmox-ai/commit/30117a875c69bf66b3544f30f03cba1fc5139c1b))
* **hermes_agent:** make codex_runner's vars public to the same play ([#890](https://github.com/dryvist/ansible-proxmox-ai/issues/890)) ([66a12dd](https://github.com/dryvist/ansible-proxmox-ai/commit/66a12dd73d9fa550c2bd5d902f00e554a54c406b))
* **isolation:** convert unreachable to a rescuable failure in isolated plays ([#883](https://github.com/dryvist/ansible-proxmox-ai/issues/883)) ([fe2d67a](https://github.com/dryvist/ansible-proxmox-ai/commit/fe2d67ad251c3e473c332748129b6461b9932b91))
* **isolation:** gather facts inside the block, not before it ([#881](https://github.com/dryvist/ansible-proxmox-ai/issues/881)) ([2a0d496](https://github.com/dryvist/ansible-proxmox-ai/commit/2a0d496a8d2ec3e6af2fd0ab88a1c8de0f052abe))
* **llm_router,hindsight_docker:** scope hindsight to the free / free-zdrless model groups ([#879](https://github.com/dryvist/ansible-proxmox-ai/issues/879)) ([1809399](https://github.com/dryvist/ansible-proxmox-ai/commit/1809399e775ff0f8913e6ed1b1bd7daa6812e3d8))
* **llm_router:** bridge hermes_agent_profiles onto llm-router hosts ([#882](https://github.com/dryvist/ansible-proxmox-ai/issues/882)) ([143d8dd](https://github.com/dryvist/ansible-proxmox-ai/commit/143d8dd82ef87e76ac91cb3a118930b049755e5e))
* **llm_router:** keep hindsight virtual key at no model access ([de441f5](https://github.com/dryvist/ansible-proxmox-ai/commit/de441f57a033e6e4f1ca19ce282356f155727b9f))
* **llm_router:** keep hindsight virtual key at no model access ([57d36a7](https://github.com/dryvist/ansible-proxmox-ai/commit/57d36a7d4eeb94c92c9bf28a0d51a911ae59868c))
* **llm_router:** match litellm's syslog lines by $programname, not $!_SYSTEMD_UNIT ([#878](https://github.com/dryvist/ansible-proxmox-ai/issues/878)) ([676db09](https://github.com/dryvist/ansible-proxmox-ai/commit/676db09aafad0a9de1b7ae399179d1135869e841))
* **llm_router:** scope every full and Hermes-profile key to reach hermes-default ([#888](https://github.com/dryvist/ansible-proxmox-ai/issues/888)) ([e024fe5](https://github.com/dryvist/ansible-proxmox-ai/commit/e024fe5ac873ce83984d95e9bc4ec806312530c8))
* **llm_router:** shorten spend-log retention from 30d to 7d ([#880](https://github.com/dryvist/ansible-proxmox-ai/issues/880)) ([7e7be61](https://github.com/dryvist/ansible-proxmox-ai/commit/7e7be619e41a79a92c8d8bf43ba547daad5957f9))
* **llm_router:** stop the rotation re-read from clobbering existing keys ([#886](https://github.com/dryvist/ansible-proxmox-ai/issues/886)) ([2420607](https://github.com/dryvist/ansible-proxmox-ai/commit/24206079e123afdec2bf4077ab3da4327b464f90))

## [0.53.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.52.1...v0.53.0) (2026-09-21)


### Features

* **hermes:** add a daily GitHub Actions cache health check ([#865](https://github.com/dryvist/ansible-proxmox-ai/issues/865)) ([c2c48cb](https://github.com/dryvist/ansible-proxmox-ai/commit/c2c48cb6fd4160621a22d23cf1c9f6decc57133f))
* **llm_router:** add a router key alias for n8n ([#863](https://github.com/dryvist/ansible-proxmox-ai/issues/863)) ([22ae264](https://github.com/dryvist/ansible-proxmox-ai/commit/22ae26402da709e5288f097697362e8b68c48e20))
* **llm_router:** add a router key alias for zammad ([#864](https://github.com/dryvist/ansible-proxmox-ai/issues/864)) ([1d2de66](https://github.com/dryvist/ansible-proxmox-ai/commit/1d2de666186a44b120e301681d63fd2400f678a9))


### Bug Fixes

* **hermes_agent:** remove master-key fallback for every store's router key ([#861](https://github.com/dryvist/ansible-proxmox-ai/issues/861)) ([aa72c87](https://github.com/dryvist/ansible-proxmox-ai/commit/aa72c87524bdacfa2969dd37085a5d9a85b073f5))
* **hindsight_docker:** add retain-scope config vars ([#862](https://github.com/dryvist/ansible-proxmox-ai/issues/862)) ([8699746](https://github.com/dryvist/ansible-proxmox-ai/commit/8699746de2eff9a6fdfdb71083a6727da4d073fa))
* **hindsight_docker:** back off before retrying a 429'd extraction call ([a6f946f](https://github.com/dryvist/ansible-proxmox-ai/commit/a6f946ff565979cc696935dee0a8ab3812d1ec27))
* **hindsight_docker:** back off before retrying a 429'd extraction call ([b12fc09](https://github.com/dryvist/ansible-proxmox-ai/commit/b12fc0942269b6dadaae1507fcbc012f352daf4c))
* **llm_router:** cap hindsight virtual key at rpm_limit 60 ([#872](https://github.com/dryvist/ansible-proxmox-ai/issues/872)) ([d83985c](https://github.com/dryvist/ansible-proxmox-ai/commit/d83985cefe143f2a78e32188176e66129c8323cd))
* **llm_router:** export OTel traces to the orchestration collector again ([#858](https://github.com/dryvist/ansible-proxmox-ai/issues/858)) ([09ec0a6](https://github.com/dryvist/ansible-proxmox-ai/commit/09ec0a6099db2eee77c58381190ecbefe70bb670))
* **llm_router:** mint every seeded key unconditionally in seed-keys.yml ([#870](https://github.com/dryvist/ansible-proxmox-ai/issues/870)) ([4fec953](https://github.com/dryvist/ansible-proxmox-ai/commit/4fec95366e554295e139454aa5f812601c6ccded))
* **llm_router:** paginate /key/list before computing live key aliases ([#867](https://github.com/dryvist/ansible-proxmox-ai/issues/867)) ([af300e8](https://github.com/dryvist/ansible-proxmox-ai/commit/af300e89815fcbd3c29afbd1ce1d03f633fa7128))
* **llm_router:** tighten admission budget, exclude cloud rungs from background health checks ([#871](https://github.com/dryvist/ansible-proxmox-ai/issues/871)) ([89d098b](https://github.com/dryvist/ansible-proxmox-ai/commit/89d098be2f96aff536690338fc8187837f528cb3))

## [0.52.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.52.0...v0.52.1) (2026-09-21)


### Bug Fixes

* **llama_cpp:** derive the models mount from tofu instead of a stale default ([#848](https://github.com/dryvist/ansible-proxmox-ai/issues/848)) ([cce5279](https://github.com/dryvist/ansible-proxmox-ai/commit/cce5279dbbed544c89a4d5bb34a1853808b4a922))
* **llm_router:** a flat-rate api_base never renders a dollar budget ([#855](https://github.com/dryvist/ansible-proxmox-ai/issues/855)) ([98d1b2b](https://github.com/dryvist/ansible-proxmox-ai/commit/98d1b2b547788fd52a3aedd3dfc90edfa50dc539))
* **llm_router:** busy studio rung hands over immediately ([#850](https://github.com/dryvist/ansible-proxmox-ai/issues/850)) ([b54fe9d](https://github.com/dryvist/ansible-proxmox-ai/commit/b54fe9de1e9820871130aa1c6587cd5c7bb79f86))
* **llm_router:** consolidate credential resolution into one dict ([#856](https://github.com/dryvist/ansible-proxmox-ai/issues/856)) ([ad01c09](https://github.com/dryvist/ansible-proxmox-ai/commit/ad01c091bfeeaa2a6ae699e9ba725aa226272a4d))
* **llm_router:** disable litellm's own prisma migrate deploy at startup ([#849](https://github.com/dryvist/ansible-proxmox-ai/issues/849)) ([2a4db31](https://github.com/dryvist/ansible-proxmox-ai/commit/2a4db31c995bbd98dc63fbdee9ead1ebd57551dc))
* **llm_router:** every fallback chain ends in the shared external continuation ([#846](https://github.com/dryvist/ansible-proxmox-ai/issues/846)) ([43445f0](https://github.com/dryvist/ansible-proxmox-ai/commit/43445f09782acb68e32963812f0bbd68b02afb0e))
* **llm_router:** rebuild re-seeds role deployments and their fallbacks ([#847](https://github.com/dryvist/ansible-proxmox-ai/issues/847)) ([bbe2446](https://github.com/dryvist/ansible-proxmox-ai/commit/bbe24465876a07a6c637063d906021f5b27651c6))
* **llm_router:** three small findings from the [#811](https://github.com/dryvist/ansible-proxmox-ai/issues/811) promotion review ([#844](https://github.com/dryvist/ansible-proxmox-ai/issues/844)) ([331a2cc](https://github.com/dryvist/ansible-proxmox-ai/commit/331a2cc4cf6c383b4cb06edbcb7022a2ea391a11))

## [0.52.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.51.0...v0.52.0) (2026-09-20)


### Features

* **llama_cpp:** enable llama-server's Prometheus metrics endpoint ([31a7628](https://github.com/dryvist/ansible-proxmox-ai/commit/31a7628d0da829ee5dd6c686ed530cd5c26c1be4))
* **llama_cpp:** enable llama-server's Prometheus metrics endpoint ([46f23c2](https://github.com/dryvist/ansible-proxmox-ai/commit/46f23c22856c3f0059400e32e02a172b69fc88d4))
* **llm_router:** 15-second admission budget and a guaranteed ladder ([9306218](https://github.com/dryvist/ansible-proxmox-ai/commit/93062188c40941b73b8c78bfea02a6b4a8e1b8ba))
* **llm_router:** 15-second admission budget and a guaranteed ladder ([c4aeab8](https://github.com/dryvist/ansible-proxmox-ai/commit/c4aeab8de2f1720c7c679a995832b7854d9f2e6e))
* **llm_router:** emit structured per-request event for review latency ([60b4fc1](https://github.com/dryvist/ansible-proxmox-ai/commit/60b4fc109cd1bd4bbfc4104c50a8ac2d7ea749c0))
* **llm_router:** emit structured per-request event for review latency ([26da54f](https://github.com/dryvist/ansible-proxmox-ai/commit/26da54fc32ef14ae7efffd71e06203055bea82aa))
* **llm_router:** gate router_settings seeding on llm_router_seed_mode ([9717d96](https://github.com/dryvist/ansible-proxmox-ai/commit/9717d965c88d491e85df15832f41fd64c1a2de88))
* **llm_router:** gate router_settings seeding on llm_router_seed_mode ([aa5a05d](https://github.com/dryvist/ansible-proxmox-ai/commit/aa5a05db1b25cb435dfcae3b559667863d810418))
* **llm_router:** gate the public CI key and its KV path behind one switch ([22414a3](https://github.com/dryvist/ansible-proxmox-ai/commit/22414a3119bb9e1829760b8dc2856d385385f3e9))
* **llm_router:** gate the public CI key and its KV path behind one switch ([5a1003c](https://github.com/dryvist/ansible-proxmox-ai/commit/5a1003c5e74ea88d966f88712af4f46265b05f0f))
* **llm_router:** review roles, Codex rungs, and the Z.ai overflow pair ([48e20cc](https://github.com/dryvist/ansible-proxmox-ai/commit/48e20ccdf3c6c144375f4adfb06b294f724b4289))
* **llm_router:** review roles, Codex rungs, and the Z.ai overflow pair ([aaf0f70](https://github.com/dryvist/ansible-proxmox-ai/commit/aaf0f708c47616525eca9e8bc592dde7c1b8aebe))
* **llm_router:** seed cheap on the GPU rung first, bounded per rung ([2bb4350](https://github.com/dryvist/ansible-proxmox-ai/commit/2bb4350e2a6a7b0ffee951a55fa3223112513e51))
* **llm_router:** seed cheap on the GPU rung first, bounded per rung ([7ec7979](https://github.com/dryvist/ansible-proxmox-ai/commit/7ec79797a22d3abb6a4fa905d709e0a3bd44c46c))


### Bug Fixes

* **ci:** cache Galaxy collections in the data-contract and llm-router-contract workflows ([540cdf6](https://github.com/dryvist/ansible-proxmox-ai/commit/540cdf69ea5b9128805c77d5fe891b6f7a6b4da9))
* **ci:** cache Galaxy collections in the data-contract and llm-router-contract workflows ([e2f6560](https://github.com/dryvist/ansible-proxmox-ai/commit/e2f6560b80c7c180be8e82f8e0d2c54dd332930c))
* **ci:** cache Galaxy collections in the Molecule workflow ([63da2b6](https://github.com/dryvist/ansible-proxmox-ai/commit/63da2b636654ae54ce3d82d9babf54d666b57e4d))
* **ci:** cache Galaxy collections in the Molecule workflow ([0bbafb1](https://github.com/dryvist/ansible-proxmox-ai/commit/0bbafb1b0cb92e34312639420fb7c63ad001933a))
* **ci:** matrix the llm-router-contract playbooks instead of a second file ([5f5f8bb](https://github.com/dryvist/ansible-proxmox-ai/commit/5f5f8bb4210c0eb101b526d686e93d6fe0e390f0))
* **ci:** move the Redis service and REQUIRE_REDIS flag to the job that needs it ([5d5a99a](https://github.com/dryvist/ansible-proxmox-ai/commit/5d5a99a233ccc41bb48614f88c9a7f4687f9aca3))
* **ci:** move the stale redis/pytest comment to the job it now describes ([2396538](https://github.com/dryvist/ansible-proxmox-ai/commit/23965381a6b16b630ce8241f53ec6270b569a3bc))
* **ci:** split llm-router contract workflow under the token-limit ceiling ([9de319f](https://github.com/dryvist/ansible-proxmox-ai/commit/9de319f3a7a07a9f1d46e7a9af8fce8946ee31b2))
* **ci:** split llm-router-contract workflow to clear the token budget ([7560129](https://github.com/dryvist/ansible-proxmox-ai/commit/7560129cdd838708213e1e5887832580bb2360ce))
* **ci:** split llm-router-contract workflow to clear the token budget ([f4c4c87](https://github.com/dryvist/ansible-proxmox-ai/commit/f4c4c87c66f3922a34853c918cec702615bef63e))
* **ci:** wrap matrix entries over ansible-lint's 120-char line limit ([aef49c9](https://github.com/dryvist/ansible-proxmox-ai/commit/aef49c99281e895e02b88fb751a61fd5db0ce2fd))
* **llama_cpp:** make llama_cpp_parallel mandatory via a single template filter ([0be7aee](https://github.com/dryvist/ansible-proxmox-ai/commit/0be7aeec5fe5212842e80f556fceefe1333d7d63))
* **llama_cpp:** make llama_cpp_parallel mandatory via a single template filter ([825d101](https://github.com/dryvist/ansible-proxmox-ai/commit/825d1011fb75480ccb44aba21c3a1e4fb3723b8e))
* **llama_cpp:** reject when the slot is busy instead of queueing ([b5c1e44](https://github.com/dryvist/ansible-proxmox-ai/commit/b5c1e4405693278a62143a977318e1769ca6822e))
* **llama_cpp:** reject when the slot is busy instead of queueing ([8c21362](https://github.com/dryvist/ansible-proxmox-ai/commit/8c2136213ecdc20a9b9b871b9fdc700d2e87bd24))
* **llama_cpp:** render concurrencyLimit at the model level ([b52efe5](https://github.com/dryvist/ansible-proxmox-ai/commit/b52efe5302322f80c07ba60eccaf8c5af792936b))
* **llama_cpp:** retire the live llama-swap unit ([542c1cc](https://github.com/dryvist/ansible-proxmox-ai/commit/542c1cc6ab41975f5949becf6c8bd219ba44327f))
* **llama_cpp:** retire the live llama-swap unit ([000fa4b](https://github.com/dryvist/ansible-proxmox-ai/commit/000fa4b43c4bae9761778872e42885603634ef74))
* **llm_router:** append the paid terminal to review-oss's chain ([a92f4e3](https://github.com/dryvist/ansible-proxmox-ai/commit/a92f4e3b1ad9e3ecbd830578731635440a1495a9))
* **llm_router:** bound every local rung's non-streaming timeout ([0d71987](https://github.com/dryvist/ansible-proxmox-ai/commit/0d71987f4aa57a4e1b8f16b465cf6a7e0607938d))
* **llm_router:** bound every local rung's non-streaming timeout ([355d53c](https://github.com/dryvist/ansible-proxmox-ai/commit/355d53c0636d4aeabff75c535c0226a90c62d398))
* **llm_router:** bound the first byte below the ingress cut, budget the retries ([849ac0c](https://github.com/dryvist/ansible-proxmox-ai/commit/849ac0c2e2d721bb36b7caef9be13badc359590d))
* **llm_router:** clamp role deployment timeout and window to base vars ([#843](https://github.com/dryvist/ansible-proxmox-ai/issues/843)) ([f41e94f](https://github.com/dryvist/ansible-proxmox-ai/commit/f41e94f44fc4e2139e4d8ce993b023e15087c3c3))
* **llm_router:** disable the unserved coder entry and pin card entries to llama-swap ([27b8144](https://github.com/dryvist/ansible-proxmox-ai/commit/27b8144ba79e748f97f3455204e0eeff17cf27c4))
* **llm_router:** disable the unserved coder entry and pin card entries to llama-swap ([333d60f](https://github.com/dryvist/ansible-proxmox-ai/commit/333d60f4295539a41bf58418092f5b5147034989))
* **llm_router:** emit max_input_tokens as an int, not a folded string ([11d2746](https://github.com/dryvist/ansible-proxmox-ai/commit/11d2746c97b60dabf8b909acd710173aebfe58bc))
* **llm_router:** emit ZAI_API_KEY into the LiteLLM environment ([d4de815](https://github.com/dryvist/ansible-proxmox-ai/commit/d4de815363f78f635c4041c527e329a97086005a))
* **llm_router:** emit ZAI_API_KEY into the LiteLLM environment ([6e124da](https://github.com/dryvist/ansible-proxmox-ai/commit/6e124da404d04afb7cb0574d0c428f2c26f01d2d))
* **llm_router:** express local-first as fallback order, not group membership ([f8ae725](https://github.com/dryvist/ansible-proxmox-ai/commit/f8ae725b9c8fada405783b25ed655b89afa18933))
* **llm_router:** express local-first as fallback order, not group membership ([1de67b6](https://github.com/dryvist/ansible-proxmox-ai/commit/1de67b6f60b52c5d4a7ad6e041da122456caa01a))
* **llm_router:** give review-oss's ladder an escape past the Z.ai pair ([6fd97d6](https://github.com/dryvist/ansible-proxmox-ai/commit/6fd97d66d27ac6eca7d0a7548f6b57c673957e7b))
* **llm_router:** grant seeded model names to live keys that lack them ([#804](https://github.com/dryvist/ansible-proxmox-ai/issues/804)) ([5ea4963](https://github.com/dryvist/ansible-proxmox-ai/commit/5ea496306e268f53ccbb2f07bc0cab8adc8bb349))
* **llm_router:** keep the callbacks note a YAML comment so the key stays at mapping depth ([70b4ac9](https://github.com/dryvist/ansible-proxmox-ai/commit/70b4ac97b03b4499b2825d7432460ee664981697))
* **llm_router:** keep the GPU entry name out of the role-params value ([7e04e76](https://github.com/dryvist/ansible-proxmox-ai/commit/7e04e76ed0a6a6da5435420738bcdbf86edacf6b))
* **llm_router:** keep the long-context escape to fast and subagent ([3423dd3](https://github.com/dryvist/ansible-proxmox-ai/commit/3423dd3ecc23d8132493b7970daa8ead3c455ce5))
* **llm_router:** litellm 1.102.0 with fallback model-access enforcement ([#845](https://github.com/dryvist/ansible-proxmox-ai/issues/845)) ([f545d7a](https://github.com/dryvist/ansible-proxmox-ai/commit/f545d7a123e75ffd5eda93e285cce7512f0e1a4a))
* **llm_router:** make the non-streaming timeout the router's own base var ([ce179d0](https://github.com/dryvist/ansible-proxmox-ai/commit/ce179d090864006aa2a854dd4d25e69b5be104b8))
* **llm_router:** render litellm callbacks as a YAML list, not a string ([1f11fdf](https://github.com/dryvist/ansible-proxmox-ai/commit/1f11fdffabd7ec060af68730b42da7aef1a2fcb2))
* **llm_router:** render litellm callbacks as a YAML list, not a string ([940a1c6](https://github.com/dryvist/ansible-proxmox-ai/commit/940a1c6174e829aedc455d280ec11ca337efd2bd))
* **llm_router:** render the syslog route before any serving state changes ([abad0c2](https://github.com/dryvist/ansible-proxmox-ai/commit/abad0c22144df8fda5bb758f2245e3ea59497102))
* **llm_router:** resolve ansible-lint and token-limit CI failures ([191203d](https://github.com/dryvist/ansible-proxmox-ai/commit/191203d52dbf3cf408d0e26fd9c89ea8dc379f90))
* **llm_router:** run the router-settings DB sync after the restart ([f84806b](https://github.com/dryvist/ansible-proxmox-ai/commit/f84806bb8207227fcafec22a74afa4b8925fd19c))
* **llm_router:** run the router-settings DB sync after the restart ([f1c053e](https://github.com/dryvist/ansible-proxmox-ai/commit/f1c053ee0037ad4c08d8d34e5968a6368f51d75f))
* **llm_router:** run the syslog route as its own play after the pool converge ([a6a5f0d](https://github.com/dryvist/ansible-proxmox-ai/commit/a6a5f0d086737d330ff9d46add2cabf3ff486e43))
* **llm_router:** run the syslog route as its own play after the pool converge ([ab39cb1](https://github.com/dryvist/ansible-proxmox-ai/commit/ab39cb1a8a6ce9ea37285b5d4699f97a4bcd56e6))
* **llm_router:** take the free cloud rungs out of every ladder ([4b8ac18](https://github.com/dryvist/ansible-proxmox-ai/commit/4b8ac188802234002f4800581468d38dc2db2e46))
* **llm_router:** take the free cloud rungs out of every ladder ([2c3ddd9](https://github.com/dryvist/ansible-proxmox-ai/commit/2c3ddd9e27ea49bf4db5daa1fd9ceedd5aa7b371))
* **llm_router:** use include_tasks so handler notify names actually resolve ([40ee08c](https://github.com/dryvist/ansible-proxmox-ai/commit/40ee08ce9f90d421bfe69082d189fab5f9fde2dd))
* **llm-router:** point the zai tier at the GLM Coding Plan endpoint ([d3831f9](https://github.com/dryvist/ansible-proxmox-ai/commit/d3831f92a9593cdccc7a90a3b5264c5ae6375746))
* **llm-router:** point the zai tier at the GLM Coding Plan endpoint ([16144f4](https://github.com/dryvist/ansible-proxmox-ai/commit/16144f499ac3248969cda365193ff2dd395f089d))
* **tests:** retype scan ignores dict-literal key position ([298c409](https://github.com/dryvist/ansible-proxmox-ai/commit/298c409910b2e56b193f9a4c33561888187cc4a9))
* **tests:** wrap long assert strings over ansible-lint's 120-char limit ([f4ce956](https://github.com/dryvist/ansible-proxmox-ai/commit/f4ce956c52a9839b24b69fd360739e758bb984d0))

## [0.51.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.50.0...v0.51.0) (2026-09-19)


### Features

* **llm_router:** 4080 session lock, KV-cache flags, fast/subagent/fast-gpu roles ([#799](https://github.com/dryvist/ansible-proxmox-ai/issues/799)) ([1a806e0](https://github.com/dryvist/ansible-proxmox-ai/commit/1a806e0eb9b4f00654f3470d6efc212f361b694b))


### Bug Fixes

* **llm_router:** merge system messages before every deployment; give cheap a fallback ladder ([#800](https://github.com/dryvist/ansible-proxmox-ai/issues/800)) ([741d1df](https://github.com/dryvist/ansible-proxmox-ai/commit/741d1df6850ba2183e228de711be365537f0e8bc))

## [0.50.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.49.0...v0.50.0) (2026-09-15)


### Features

* **hermes_agent:** add three recurring jobs, a backlog sweeper, and a daily-status board summary ([#770](https://github.com/dryvist/ansible-proxmox-ai/issues/770)) ([8ee004f](https://github.com/dryvist/ansible-proxmox-ai/commit/8ee004f7584540fd9f85564c69328f097f1069fe))
* **llm_router:** per-model max_parallel_requests on the large tier ([#778](https://github.com/dryvist/ansible-proxmox-ai/issues/778)) ([f78c772](https://github.com/dryvist/ansible-proxmox-ai/commit/f78c772cb838bb50764a43a376d3a27f9dfb475d))
* **llm:** CPU MoE/9B pool + tofu-derived scaler ([#786](https://github.com/dryvist/ansible-proxmox-ai/issues/786)) ([d02e36b](https://github.com/dryvist/ansible-proxmox-ai/commit/d02e36b6e1eb6e57017dfebf4a5b8989cd5f08ad))


### Bug Fixes

* **llm_router:** dedup seeded keys against full /key/list objects ([150c08a](https://github.com/dryvist/ansible-proxmox-ai/commit/150c08adba3f64ad9dcea99e829f991e0b4867d7))
* **llm_router:** dedup seeded keys against full /key/list objects ([26e9e32](https://github.com/dryvist/ansible-proxmox-ai/commit/26e9e329d57a57f119ddd8adb37556c22b9c6e61))
* **llm_router:** read real deployments from /v2/model/info when retiring alias shadows ([#795](https://github.com/dryvist/ansible-proxmox-ai/issues/795)) ([9a9aea9](https://github.com/dryvist/ansible-proxmox-ai/commit/9a9aea97022d1fefb7f451c2db7e749d0af6446a))

## [0.49.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.48.0...v0.49.0) (2026-09-13)


### Features

* **hermes_agent:** add needs_triage and busy lanes to the Vikunja bridge ([#764](https://github.com/dryvist/ansible-proxmox-ai/issues/764)) ([8ee13b3](https://github.com/dryvist/ansible-proxmox-ai/commit/8ee13b3e62f858f1b8d634390643bdd9fee825df))


### Bug Fixes

* **ansible:** disable PTY for the PCT transport ([#787](https://github.com/dryvist/ansible-proxmox-ai/issues/787)) ([531c206](https://github.com/dryvist/ansible-proxmox-ai/commit/531c2068553ebe2f4a69e7f163b821edec32ad9f))
* **hermes_agent:** re-anchor and rewrite the remaining agent-side patches (PR I) ([#760](https://github.com/dryvist/ansible-proxmox-ai/issues/760)) ([6222ca4](https://github.com/dryvist/ansible-proxmox-ai/commit/6222ca488562066db49a7a7c1a35b538c45e102a))
* **hermes_agent:** retire pinned-source patches upstream now supplies (PR A) ([#751](https://github.com/dryvist/ansible-proxmox-ai/issues/751)) ([bfadbf6](https://github.com/dryvist/ansible-proxmox-ai/commit/bfadbf6353a5b15f22ac50574cd0e98e94e6d882))
* **openbao_secrets:** re-add the github-actions and prometheus router-key domains ([e6700ab](https://github.com/dryvist/ansible-proxmox-ai/commit/e6700abd78c828858c625f32e9bde53528073d99))

## [0.48.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.47.0...v0.48.0) (2026-09-13)


### Features

* **llamaindex:** required-source assert, embed alias, freshness sentinel ([#781](https://github.com/dryvist/ansible-proxmox-ai/issues/781)) ([5e6ae57](https://github.com/dryvist/ansible-proxmox-ai/commit/5e6ae571e7e85d7c493be298236e3212e827b5d0))
* **llm_router:** ship the router's journal to index=llm via rsyslog ([#776](https://github.com/dryvist/ansible-proxmox-ai/issues/776)) ([506aac7](https://github.com/dryvist/ansible-proxmox-ai/commit/506aac7ef1b34e0845c3e33ac634c89a93e1afb8))
* **llm_router:** six-segment Hermes fallback chain ([#761](https://github.com/dryvist/ansible-proxmox-ai/issues/761)) ([2260ab3](https://github.com/dryvist/ansible-proxmox-ai/commit/2260ab33b28dfd79fe9759de0b80ee05544147fe))
* **llm_router:** wire LiteLLM alerting to the ntfy hub, drop otel callback ([#777](https://github.com/dryvist/ansible-proxmox-ai/issues/777)) ([7c34569](https://github.com/dryvist/ansible-proxmox-ai/commit/7c34569b7b6d226689810a9412c5644e1c6e14c5))


### Bug Fixes

* **ansible.cfg:** size forks to the execution plane shared worker budget ([#772](https://github.com/dryvist/ansible-proxmox-ai/issues/772)) ([2b01e02](https://github.com/dryvist/ansible-proxmox-ai/commit/2b01e021690fa2e319e5b2b0c05c2539dcc26c15))
* **deps:** pin the community.proxmox fork that carries the pct_remote fixes ([#780](https://github.com/dryvist/ansible-proxmox-ai/issues/780)) ([0729a87](https://github.com/dryvist/ansible-proxmox-ai/commit/0729a871d25a7965a8eb2f17b121f2fea527a7ab))

## [0.47.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.46.0...v0.47.0) (2026-09-12)


### Features

* **llm_router:** best/default capability aliases ([#750](https://github.com/dryvist/ansible-proxmox-ai/issues/750)) ([a738b2f](https://github.com/dryvist/ansible-proxmox-ai/commit/a738b2f4a9e9e6dba9cf7d04f81ac83d08171f66))


### Bug Fixes

* **openbao_secrets:** unlist the bare provider-key path until its grant lands ([#767](https://github.com/dryvist/ansible-proxmox-ai/issues/767)) ([0731a8c](https://github.com/dryvist/ansible-proxmox-ai/commit/0731a8c2b848f1259985e73beafd3dd5c1205112))

## [0.46.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.45.1...v0.46.0) (2026-09-12)


### Features

* **llm_router:** separate credential for one OpenRouter rung ([#749](https://github.com/dryvist/ansible-proxmox-ai/issues/749)) ([e2f0c38](https://github.com/dryvist/ansible-proxmox-ai/commit/e2f0c382724603580b2218319ac2979bc76f7aa1))


### Bug Fixes

* **llm_router:** assert seed-key format without the value in the result ([#752](https://github.com/dryvist/ansible-proxmox-ai/issues/752)) ([805edb6](https://github.com/dryvist/ansible-proxmox-ai/commit/805edb649c27e75b6e321ca8f3587dce3d267847))
* **llm_router:** fail loud, by alias, on an invalid seeded virtual-key format ([#747](https://github.com/dryvist/ansible-proxmox-ai/issues/747)) ([3852a96](https://github.com/dryvist/ansible-proxmox-ai/commit/3852a96f8036f75a48469f9b5dc408d742b8feb3))
* **site:** isolate play failures so one dead host cannot end the run ([#762](https://github.com/dryvist/ansible-proxmox-ai/issues/762)) ([bb9cbb9](https://github.com/dryvist/ansible-proxmox-ai/commit/bb9cbb9a5784ce46b33788294df7ceb33902100f))

## [0.45.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.45.0...v0.45.1) (2026-09-12)


### Bug Fixes

* **runner:** fall back to the ansible identity when semaphore login fails ([#741](https://github.com/dryvist/ansible-proxmox-ai/issues/741)) ([862892e](https://github.com/dryvist/ansible-proxmox-ai/commit/862892e1e8d72f72b3d2a847fa9f46863f75607d))

## [0.45.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.44.0...v0.45.0) (2026-09-12)


### Features

* **openbao_secrets:** fetch the github-actions router key ([7611fe1](https://github.com/dryvist/ansible-proxmox-ai/commit/7611fe1c55d7e9c0adf9ce1be416ff37a2f381d5))


### Bug Fixes

* **ansible.cfg:** raise default forks to match documented run command ([a083760](https://github.com/dryvist/ansible-proxmox-ai/commit/a0837603b720d14b49067246d637c9f8285de130))
* **openbao_secrets:** unlist apps/prometheus and apps/github-actions until their grants land ([#739](https://github.com/dryvist/ansible-proxmox-ai/issues/739)) ([83569d4](https://github.com/dryvist/ansible-proxmox-ai/commit/83569d45cfe3ed5da3717c6bfde8f8241ac38615))

## [0.44.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.43.0...v0.44.0) (2026-09-12)


### Features

* **openbao_secrets:** read the per-caller router key paths as optional ([c573995](https://github.com/dryvist/ansible-proxmox-ai/commit/c5739955e3250c215d8c55ac7f78313488cb552d))
* **runner:** authenticate as the execution plane's own identity when its credential is present ([#733](https://github.com/dryvist/ansible-proxmox-ai/issues/733)) ([fcc49b3](https://github.com/dryvist/ansible-proxmox-ai/commit/fcc49b34732d50d82e14d7b037829cda472f2415))

## [0.43.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.42.0...v0.43.0) (2026-09-12)


### Features

* **ci:** run only the molecule scenarios a pull request touches ([#726](https://github.com/dryvist/ansible-proxmox-ai/issues/726)) ([ac3785d](https://github.com/dryvist/ansible-proxmox-ai/commit/ac3785d690b92cc29999dae42bb70de9aa577d66))


### Bug Fixes

* **openbao_secrets:** unlist apps/github-actions path until its grant lands ([#729](https://github.com/dryvist/ansible-proxmox-ai/issues/729)) ([78a1d0d](https://github.com/dryvist/ansible-proxmox-ai/commit/78a1d0d30ecada5eacb5d33b3d58f908f3605c46))

## [0.42.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.41.0...v0.42.0) (2026-09-12)


### Features

* **llm_router:** register a github-actions virtual key ([#720](https://github.com/dryvist/ansible-proxmox-ai/issues/720)) ([52b6f04](https://github.com/dryvist/ansible-proxmox-ai/commit/52b6f0436331a1b9ca34c020b25cee645da80a34))


### Bug Fixes

* **openbao_secrets:** unlist opencode path until its grant lands ([#725](https://github.com/dryvist/ansible-proxmox-ai/issues/725)) ([b999d43](https://github.com/dryvist/ansible-proxmox-ai/commit/b999d4323a5c60e7b702599e764e67ef648942a7))

## [0.41.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.40.0...v0.41.0) (2026-09-12)


### Features

* **hermes_agent:** typed triage and per-type closure in zammad-review cron ([#705](https://github.com/dryvist/ansible-proxmox-ai/issues/705)) ([3bbff39](https://github.com/dryvist/ansible-proxmox-ai/commit/3bbff395c5f88e2efde5f07a8c3bbfd9d32efa08))

## [0.40.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.39.1...v0.40.0) (2026-09-12)


### Features

* **llm_router:** add OpenCode Go subscription models and priority routing ([#694](https://github.com/dryvist/ansible-proxmox-ai/issues/694)) ([fca0a4d](https://github.com/dryvist/ansible-proxmox-ai/commit/fca0a4d607b54fb64919e954094bc5981d73e218))
* **llm_router:** Authelia generic-OIDC SSO for the admin UI ([#693](https://github.com/dryvist/ansible-proxmox-ai/issues/693)) ([346defd](https://github.com/dryvist/ansible-proxmox-ai/commit/346defde56153c4fd796ee6d02c4d266d656aa72))
* **llm_router:** keep a bounded per-request record so serving share is measurable ([#697](https://github.com/dryvist/ansible-proxmox-ai/issues/697)) ([6f1e7a6](https://github.com/dryvist/ansible-proxmox-ai/commit/6f1e7a69b800a0ee3758513d73df6849a0c23e3c))
* **llm_router:** probe the endpoints for what the registry claims is served ([#703](https://github.com/dryvist/ansible-proxmox-ai/issues/703)) ([135a017](https://github.com/dryvist/ansible-proxmox-ai/commit/135a0173741b497b1a1242bce3d7ce56267aaf7b))


### Bug Fixes

* **hermes_agent:** pause the unmanaged splunk-auto-ssh-burst cron ([#698](https://github.com/dryvist/ansible-proxmox-ai/issues/698)) ([60aa280](https://github.com/dryvist/ansible-proxmox-ai/commit/60aa280d8073d51a04a3ce3571d6540e4a6d7a03))
* **hermes_agent:** refresh installer sha for 2026.8.31 ([ead554e](https://github.com/dryvist/ansible-proxmox-ai/commit/ead554ef4382bc9a52af4b12d914e3bf90e378b9))
* **llm_router:** carry the OpenRouter spend ceiling over a weekly period ([#702](https://github.com/dryvist/ansible-proxmox-ai/issues/702)) ([6d29779](https://github.com/dryvist/ansible-proxmox-ai/commit/6d297792efe387b239821681a26a1c3d81668024))
* **llm_router:** compare the gate listing against the whole registry, not the enabled set ([#706](https://github.com/dryvist/ansible-proxmox-ai/issues/706)) ([781dd0b](https://github.com/dryvist/ansible-proxmox-ai/commit/781dd0b6607647637bf04deb5319a05923ef364d))
* **llm_router:** declare the subscription tier's credential in the registry ([#707](https://github.com/dryvist/ansible-proxmox-ai/issues/707)) ([0540a77](https://github.com/dryvist/ansible-proxmox-ai/commit/0540a77e50e97b944bc888d6e214c77fe3fe2a95))
* **llm_router:** key fallbacks by every name that reaches the primary ([#700](https://github.com/dryvist/ansible-proxmox-ai/issues/700)) ([0cc868f](https://github.com/dryvist/ansible-proxmox-ai/commit/0cc868f33c3985875bd8963ad8632c0414740522))
* **llm_router:** key fallbacks by every servable id and alias, fail-quick on a busy slot ([#713](https://github.com/dryvist/ansible-proxmox-ai/issues/713)) ([5b8d1cb](https://github.com/dryvist/ansible-proxmox-ai/commit/5b8d1cb41c39f606e572d048fa171969f50f2adf))
* **llm_router:** set the log level through LITELLM_LOG; compute the serving share on a timer ([#710](https://github.com/dryvist/ansible-proxmox-ai/issues/710)) ([0bf944f](https://github.com/dryvist/ansible-proxmox-ai/commit/0bf944f3cf1d84c11359a7aa14b11ff8b7b31dde))
* **llm_router:** stop the OIDC admin identity from falling back to a literal ([#711](https://github.com/dryvist/ansible-proxmox-ai/issues/711)) ([c46867e](https://github.com/dryvist/ansible-proxmox-ai/commit/c46867edc20ad9a1e3da064f31b5eb955fd731d6))
* **molecule:** default qdrant fixture api key in converge playbook ([3c51e9e](https://github.com/dryvist/ansible-proxmox-ai/commit/3c51e9e29dde191dc2231c7ac47a15de38ada167))
* **molecule:** default qdrant fixture api key in converge playbook ([9fa821a](https://github.com/dryvist/ansible-proxmox-ai/commit/9fa821ab3105f6a6d2525b4888eb629e1678da93))
* **registry:** derive open_webui/hindsight/llama_cpp model ids from the registry ([#696](https://github.com/dryvist/ansible-proxmox-ai/issues/696)) ([8834f40](https://github.com/dryvist/ansible-proxmox-ai/commit/8834f4024b92fee5aa79cb2ac675234b28fa8cc8))
* **registry:** finding 6 (bidirectional llama_cpp guard) + Phase 3 leftovers ([#712](https://github.com/dryvist/ansible-proxmox-ai/issues/712)) ([62d1eb9](https://github.com/dryvist/ansible-proxmox-ai/commit/62d1eb93a4648983ed2c31bc20e9753e0457429b))
* **registry:** repoint the free Hermes rung at a servable upstream ([#701](https://github.com/dryvist/ansible-proxmox-ai/issues/701)) ([fcd4931](https://github.com/dryvist/ansible-proxmox-ai/commit/fcd4931fb98dfaa0d6664da9bbab5f7b929f5259))

## [0.39.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.39.0...v0.39.1) (2026-09-09)


### Bug Fixes

* **openbao_secrets:** keep the login failure reason so its guards can fire ([#686](https://github.com/dryvist/ansible-proxmox-ai/issues/686)) ([169cff1](https://github.com/dryvist/ansible-proxmox-ai/commit/169cff18e36325e6bb954ff438e7122021b0b295))

## [0.39.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.38.1...v0.39.0) (2026-09-09)


### Features

* **llama_cpp:** add a coding rung on the GPU guest beside the general one ([#678](https://github.com/dryvist/ansible-proxmox-ai/issues/678)) ([ae5ccdf](https://github.com/dryvist/ansible-proxmox-ai/commit/ae5ccdf3c628197e117f73ff144c986f7ea07d7a))
* **llm_router:** publish delegation hints on the model contract ([#677](https://github.com/dryvist/ansible-proxmox-ai/issues/677)) ([9dbc1ad](https://github.com/dryvist/ansible-proxmox-ai/commit/9dbc1adc62d0d18567433216de1b21dd461b6069))


### Bug Fixes

* make required-environment guards able to fail ([#680](https://github.com/dryvist/ansible-proxmox-ai/issues/680)) ([2896847](https://github.com/dryvist/ansible-proxmox-ai/commit/2896847802b8f2c96a71d6e5fd4461079e927b27))
* **openbao_secrets:** skip a domain this host may not redeem, keep every other failure fatal ([#683](https://github.com/dryvist/ansible-proxmox-ai/issues/683)) ([8e7e399](https://github.com/dryvist/ansible-proxmox-ai/commit/8e7e399f29485644f52e121ff0ce6cb28a47995b))
* **phoenix_docker:** make the healthcheck runnable in a shell-less image ([#668](https://github.com/dryvist/ansible-proxmox-ai/issues/668)) ([8a77ae0](https://github.com/dryvist/ansible-proxmox-ai/commit/8a77ae055e5b797dedd2f69cfb7fb15e8141f63b))
* **roles:** state that a variable must be set, not where to store it ([#682](https://github.com/dryvist/ansible-proxmox-ai/issues/682)) ([c43c8a7](https://github.com/dryvist/ansible-proxmox-ai/commit/c43c8a7e479787255fe5d0fd492bf0cc21bcc09e))

## [0.38.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.38.0...v0.38.1) (2026-09-05)


### Bug Fixes

* **lint:** clear three latent lint failures ([#672](https://github.com/dryvist/ansible-proxmox-ai/issues/672)) ([3873d83](https://github.com/dryvist/ansible-proxmox-ai/commit/3873d8391edc3ce55588274319f281d91faa0604))

## [0.38.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.37.0...v0.38.0) (2026-09-05)


### Features

* **hermes_agent:** disable the retired docs-sync cron ([#667](https://github.com/dryvist/ansible-proxmox-ai/issues/667)) ([69c6f1b](https://github.com/dryvist/ansible-proxmox-ai/commit/69c6f1b5a2f803e3a11d2d79d549df9066af3cde))

## [0.37.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.36.0...v0.37.0) (2026-09-05)


### Features

* **clickhouse-docker:** add dedicated ClickHouse server role ([0c4ea8d](https://github.com/dryvist/ansible-proxmox-ai/commit/0c4ea8d7216139b96718d97a198479406b253786))
* **clickhouse-docker:** add dedicated ClickHouse server role ([987ac3e](https://github.com/dryvist/ansible-proxmox-ai/commit/987ac3e7a7485281e8dc6f2e9c6ee9c7651a0318))


### Bug Fixes

* **langfuse-docker:** harden the ClickHouse upgrade path ([#660](https://github.com/dryvist/ansible-proxmox-ai/issues/660)) ([256b0db](https://github.com/dryvist/ansible-proxmox-ai/commit/256b0db9bebdf8bb0990f58d775b724f81d02cee))
* **openbao_secrets:** make the unseeded ai/phoenix path optional ([#662](https://github.com/dryvist/ansible-proxmox-ai/issues/662)) ([759a344](https://github.com/dryvist/ansible-proxmox-ai/commit/759a3442afa56d4a86c1e4b971cfaa0ea001a9e0))
* **openbao_secrets:** move fail-loud contract out of defaults/main.yml ([98cec37](https://github.com/dryvist/ansible-proxmox-ai/commit/98cec37d0379db3f6a704ba31f807c9e00134def))

## [0.36.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.35.3...v0.36.0) (2026-09-03)


### Features

* **ci:** auto-fix the Hermes installer sha256 on Renovate branches ([92edbbe](https://github.com/dryvist/ansible-proxmox-ai/commit/92edbbe0f4a72af894c0ebbda2d4141792ae75c9))
* **ci:** auto-fix the Hermes installer sha256 on Renovate branches ([fef5e2d](https://github.com/dryvist/ansible-proxmox-ai/commit/fef5e2d8ac06beb84b06bc81774d24508b704b89))
* **fabric_watchdog:** add a pool-wait gauge for cron slot starvation ([#621](https://github.com/dryvist/ansible-proxmox-ai/issues/621)) ([177d7e0](https://github.com/dryvist/ansible-proxmox-ai/commit/177d7e0db81535b86fc4d5b683d3d4b10272c632))
* **fabric_watchdog:** alert on the absence of successful scheduled runs ([#611](https://github.com/dryvist/ansible-proxmox-ai/issues/611)) ([3d01284](https://github.com/dryvist/ansible-proxmox-ai/commit/3d01284f82afc692abb65567cd00c40e2ba8b9bc))
* **fabric_watchdog:** probe whether the memory dependency gate accepts the installed client ([#628](https://github.com/dryvist/ansible-proxmox-ai/issues/628)) ([01f6ca3](https://github.com/dryvist/ansible-proxmox-ai/commit/01f6ca3d023eed59bde520e8becd093806987e72))
* **herdr:** converge the herdr guests from the nix-ai flake ([#599](https://github.com/dryvist/ansible-proxmox-ai/issues/599)) ([87858f8](https://github.com/dryvist/ansible-proxmox-ai/commit/87858f872e9f800d659d0514bded4573cc5ff0ae))
* **hermes_agent:** hourly cause-grouped rollup of failing cron jobs ([#645](https://github.com/dryvist/ansible-proxmox-ai/issues/645)) ([9e86c59](https://github.com/dryvist/ansible-proxmox-ai/commit/9e86c59f12808a7341c384b73f091417d753ed6c))
* **hermes_agent:** log every kanban dispatch tick outcome, not only spawns ([#648](https://github.com/dryvist/ansible-proxmox-ai/issues/648)) ([bf594cc](https://github.com/dryvist/ansible-proxmox-ai/commit/bf594ccea9cc5b92a5ad6aa48fa762babd10e56f))
* **hermes_agent:** surface a tripped memory breaker and date recalled baselines ([#651](https://github.com/dryvist/ansible-proxmox-ai/issues/651)) ([e953581](https://github.com/dryvist/ansible-proxmox-ai/commit/e953581b7fdb381c9c02fed7cf9833102b23e056))
* **langfuse_docker:** step ClickHouse and pin the v4 dual write mode ([#634](https://github.com/dryvist/ansible-proxmox-ai/issues/634)) ([0ff8287](https://github.com/dryvist/ansible-proxmox-ai/commit/0ff8287a7d9a521d07a839c8fb34d5f18478812d))
* **llm_router:** reconcile a role deployment whose registry target moved ([#652](https://github.com/dryvist/ansible-proxmox-ai/issues/652)) ([455e947](https://github.com/dryvist/ansible-proxmox-ai/commit/455e947b9c62ca35b6598e96f594f38f060d148a))
* **llm_router:** register a per-caller virtual key instead of sharing the master key ([#654](https://github.com/dryvist/ansible-proxmox-ai/issues/654)) ([89e3550](https://github.com/dryvist/ansible-proxmox-ai/commit/89e35506b98de8d8af6c75b925af4ee42a765e74))
* **phoenix:** add Arize Phoenix as a second OTLP trace sink ([1f4947e](https://github.com/dryvist/ansible-proxmox-ai/commit/1f4947eddbad5e89f7a6cbdc055bc1c3bf027355))
* **phoenix:** add Arize Phoenix as a second OTLP trace sink ([9e5e6eb](https://github.com/dryvist/ansible-proxmox-ai/commit/9e5e6ebe3768898a8726b10d68770c10984c31ba))


### Bug Fixes

* **ci:** add missing YAML document-start marker ([9d48fa8](https://github.com/dryvist/ansible-proxmox-ai/commit/9d48fa8a45382518743de7ac6373675b2c4ecb67))
* **fabric_watchdog:** evaluate every scheduler root, keyed by (profile, job) ([#613](https://github.com/dryvist/ansible-proxmox-ai/issues/613)) ([d66bfd7](https://github.com/dryvist/ansible-proxmox-ai/commit/d66bfd7872b240617b281bc2d52aaf45e2a09651))
* **fabric_watchdog:** require a new success to clear an absence alert ([#624](https://github.com/dryvist/ansible-proxmox-ai/issues/624)) ([1844743](https://github.com/dryvist/ansible-proxmox-ai/commit/18447437f38019f73db0c79ee705cd502db027b5))
* **hermes_agent:** bound the non-streaming stale timeout like the streaming one ([#605](https://github.com/dryvist/ansible-proxmox-ai/issues/605)) ([ffd2230](https://github.com/dryvist/ansible-proxmox-ai/commit/ffd223007a5b994ca6959ee423a5d43f8d252bcf))
* **hermes_agent:** derive the cron pool hold ceiling from job cadence ([#620](https://github.com/dryvist/ansible-proxmox-ai/issues/620)) ([c7acbc1](https://github.com/dryvist/ansible-proxmox-ai/commit/c7acbc1f45fdb539c94909eac7c5bc9023453f75))
* **hermes_agent:** drain in-flight cron runs before restarting the gateway ([#614](https://github.com/dryvist/ansible-proxmox-ai/issues/614)) ([48b563c](https://github.com/dryvist/ansible-proxmox-ai/commit/48b563c3e379489447d444c59e9ebaa368a2b559))
* **hermes_agent:** drop the cron delivery wrapper and ladder repeated failures ([#643](https://github.com/dryvist/ansible-proxmox-ai/issues/643)) ([3793b22](https://github.com/dryvist/ansible-proxmox-ai/commit/3793b222ca05441df524d8be28c643d7751011eb))
* **hermes_agent:** hourly board digest with a stall ladder; gate the wired-trajectory verdict ([#644](https://github.com/dryvist/ansible-proxmox-ai/issues/644)) ([ec6863f](https://github.com/dryvist/ansible-proxmox-ai/commit/ec6863f6a2ba4c6f752ff80f6f3bbc581574f5d7))
* **hermes_agent:** judge the report body, not the mandated attribution footer ([#630](https://github.com/dryvist/ansible-proxmox-ai/issues/630)) ([ead3a8a](https://github.com/dryvist/ansible-proxmox-ai/commit/ead3a8a3544e71c9f8c8c9e6e3de7c6ecffca7cb))
* **hermes_agent:** keep the evidence when a cron run fails ([#649](https://github.com/dryvist/ansible-proxmox-ai/issues/649)) ([b6ac893](https://github.com/dryvist/ansible-proxmox-ai/commit/b6ac8937a566c1de4b021f96fa7c3002d055f855))
* **hermes_agent:** log what the drain scanned, not just that it found nothing ([#619](https://github.com/dryvist/ansible-proxmox-ai/issues/619)) ([8f3e92e](https://github.com/dryvist/ansible-proxmox-ai/commit/8f3e92e6935af63bbbb4355e25b4d580f2634067))
* **hermes_agent:** make the Hindsight lazy-dep gate accept the installed client ([#627](https://github.com/dryvist/ansible-proxmox-ai/issues/627)) ([fc922d4](https://github.com/dryvist/ansible-proxmox-ai/commit/fc922d48455669729120cbc0701739febc4e8774))
* **hermes_agent:** match the gateway process by its script path in the one-gateway gate ([e9b5717](https://github.com/dryvist/ansible-proxmox-ai/commit/e9b571737bdf0005525cd50e11e0ab8c49d41d24))
* **hermes_agent:** match the gateway process by its script path in the one-gateway gate ([d7040a2](https://github.com/dryvist/ansible-proxmox-ai/commit/d7040a2f70e743a49bbe1423161a3991d6cfc0a5))
* **hermes_agent:** move the prompt catalog pin to the triage query fix ([#629](https://github.com/dryvist/ansible-proxmox-ai/issues/629)) ([5788f5f](https://github.com/dryvist/ansible-proxmox-ai/commit/5788f5fb5f4807879844b656f9cc690fc759ff1e))
* **hermes_agent:** namespace the read-back so it stops shadowing a sibling ([#623](https://github.com/dryvist/ansible-proxmox-ai/issues/623)) ([7e7be4a](https://github.com/dryvist/ansible-proxmox-ai/commit/7e7be4a82807a0703315ca3b20d380d807e3a476))
* **hermes_agent:** pin SSL_CERT_FILE to the distro CA bundle ([#609](https://github.com/dryvist/ansible-proxmox-ai/issues/609)) ([b4addad](https://github.com/dryvist/ansible-proxmox-ai/commit/b4addadff8346f4f91f781d61684cc2030af2c32))
* **hermes_agent:** re-anchor four cron delivery patches on the 2026.8.27 source ([#647](https://github.com/dryvist/ansible-proxmox-ai/issues/647)) ([b95ca49](https://github.com/dryvist/ansible-proxmox-ai/commit/b95ca4925da3706e4876dad1ee710cd54b2b859f))
* **hermes_agent:** render operational .env settings into every profile store ([#615](https://github.com/dryvist/ansible-proxmox-ai/issues/615)) ([1f476dd](https://github.com/dryvist/ansible-proxmox-ai/commit/1f476dd178bac100f954ab11696db132610b74c6))
* **hermes_agent:** stop delivering misleading remediation on cron failures ([#618](https://github.com/dryvist/ansible-proxmox-ai/issues/618)) ([eb7a921](https://github.com/dryvist/ansible-proxmox-ai/commit/eb7a9214bd074c4e6c32dd3f50421c5affd9fdca))
* **hermes_agent:** Studio never spawns a gateway; the converge asserts exactly one ([#642](https://github.com/dryvist/ansible-proxmox-ai/issues/642)) ([ea2fa75](https://github.com/dryvist/ansible-proxmox-ai/commit/ea2fa75ab4f40547144a3b729c5779a471a661f3))
* **hermes_agent:** surface the drain decisions in the converge output ([#617](https://github.com/dryvist/ansible-proxmox-ai/issues/617)) ([eaba387](https://github.com/dryvist/ansible-proxmox-ai/commit/eaba3870271e85bb5e48a64734bff2a5b1ccc466))
* **hermes_agent:** tag every cron conversation with its job name ([#625](https://github.com/dryvist/ansible-proxmox-ai/issues/625)) ([f9d4d86](https://github.com/dryvist/ansible-proxmox-ai/commit/f9d4d86e0893db4b3f00eadf564efb18200e42a3))
* **hermes_agent:** verify wall-clock patch by ordering, not contiguity ([#603](https://github.com/dryvist/ansible-proxmox-ai/issues/603)) ([9ae4525](https://github.com/dryvist/ansible-proxmox-ai/commit/9ae452506c4203d5509a8c859cf9286dfe4dd72c))
* **hermes_agent:** widen the provider-error snippet so a cause is not cut in half ([#622](https://github.com/dryvist/ansible-proxmox-ai/issues/622)) ([dbb30e2](https://github.com/dryvist/ansible-proxmox-ai/commit/dbb30e2bbce0624a37d6e7cf5da638980f7667ec))
* **inventory:** converge the langfuse guest over direct ssh ([#638](https://github.com/dryvist/ansible-proxmox-ai/issues/638)) ([98cc7a5](https://github.com/dryvist/ansible-proxmox-ai/commit/98cc7a573b719f7a1bc7d38f3a1322771c1c453b))
* **inventory:** define the router master key fallback for every host ([#650](https://github.com/dryvist/ansible-proxmox-ai/issues/650)) ([be34a8a](https://github.com/dryvist/ansible-proxmox-ai/commit/be34a8ad639a1739893562977ae5321016bbc93b))
* **inventory:** move the light serving tier to direct-ssh converge ([#601](https://github.com/dryvist/ansible-proxmox-ai/issues/601)) ([03223ed](https://github.com/dryvist/ansible-proxmox-ai/commit/03223ed07eac6c68f6b2e63789ada7192545694d))
* **langfuse_docker:** derive the router endpoint for this guest ([#640](https://github.com/dryvist/ansible-proxmox-ai/issues/640)) ([ea8f1cb](https://github.com/dryvist/ansible-proxmox-ai/commit/ea8f1cb69446025d12af091e73b32ffcff62abcd))
* **langfuse_docker:** name the router host in the outbound allowlist ([#641](https://github.com/dryvist/ansible-proxmox-ai/issues/641)) ([597d344](https://github.com/dryvist/ansible-proxmox-ai/commit/597d34488291b65fd5d26d53bd54fd02fae95e36))
* **langfuse_docker:** probe the worker health route over IPv4 ([#639](https://github.com/dryvist/ansible-proxmox-ai/issues/639)) ([93fa4f3](https://github.com/dryvist/ansible-proxmox-ai/commit/93fa4f3b7309a12b0e9266fba2940b2d5745f5e0))
* **llm_router:** cap admission on every local tier, not just the large one ([#635](https://github.com/dryvist/ansible-proxmox-ai/issues/635)) ([5366e7e](https://github.com/dryvist/ansible-proxmox-ai/commit/5366e7ea066ce6ccbb9e337755605f92718ddb32))
* **llm_router:** key the context-window escape hatch on every group that can raise ([#626](https://github.com/dryvist/ansible-proxmox-ai/issues/626)) ([75f3498](https://github.com/dryvist/ansible-proxmox-ai/commit/75f349874fc0eeefcbe7a75e6ff4639a8273c76c))
* **llm_router:** let an over-long request skip the narrow local fallback rung ([#610](https://github.com/dryvist/ansible-proxmox-ai/issues/610)) ([5d647a2](https://github.com/dryvist/ansible-proxmox-ai/commit/5d647a2223ed6b931d73a97b7c7cb6a82df78c83))
* **llm_router:** order narrow fallback legs behind the rungs that can serve ([#631](https://github.com/dryvist/ansible-proxmox-ai/issues/631)) ([5dfcfef](https://github.com/dryvist/ansible-proxmox-ai/commit/5dfcfefce356b8043ca93c946f03386a03f0dbf4))
* **llm_router:** stop the global cost handler crash, repoint dead aliases, fall back cloud-to-local ([#637](https://github.com/dryvist/ansible-proxmox-ai/issues/637)) ([1e9c592](https://github.com/dryvist/ansible-proxmox-ai/commit/1e9c5928f7c3d7f5b2b74ea152f66e6059c36a68))
* **llm-router:** serve and advertise one context window on the local fallback rung ([#612](https://github.com/dryvist/ansible-proxmox-ai/issues/612)) ([84a4671](https://github.com/dryvist/ansible-proxmox-ai/commit/84a46717ebbdc6a8c5b39afbd1215901fc29aacf))
* **openbao_secrets:** declare the feature-gated KV paths optional ([#636](https://github.com/dryvist/ansible-proxmox-ai/issues/636)) ([c64a6a3](https://github.com/dryvist/ansible-proxmox-ai/commit/c64a6a3d254bfd930385c0a92c50228ad7b3d336))
* **openbao_secrets:** fail loud on missing or unreadable secrets ([#633](https://github.com/dryvist/ansible-proxmox-ai/issues/633)) ([4723b9e](https://github.com/dryvist/ansible-proxmox-ai/commit/4723b9edb764750b122b110150a6fcf9fc59df42))
* **openbao_secrets:** stop reading the router key paths before their grant exists ([a66e498](https://github.com/dryvist/ansible-proxmox-ai/commit/a66e498d76bbe0e97c09abc8281fa7c3b89ec396))
* **openbao_secrets:** stop reading the router key paths before their grant exists ([d9d7308](https://github.com/dryvist/ansible-proxmox-ai/commit/d9d7308ec6ea59ebaff8268d40f723451c825b54))
* **phoenix:** keep site.yml and the OpenBao defaults under their token budgets ([cd84958](https://github.com/dryvist/ansible-proxmox-ai/commit/cd84958ed70a20420fabd8eade3b6192bc0ed5ff))
* **playbooks:** tag the Hermes fleet plays llm ([#602](https://github.com/dryvist/ansible-proxmox-ai/issues/602)) ([7ccbd75](https://github.com/dryvist/ansible-proxmox-ai/commit/7ccbd75915573307d4dbf086828386129b4cf755))

## [0.35.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.35.2...v0.35.3) (2026-08-29)


### Bug Fixes

* exempt tag-derived Hermes agents from registry/render parity guard ([65ce145](https://github.com/dryvist/ansible-proxmox-ai/commit/65ce1455dfe71a775e2133b673d25aa12c761cb6))
* exempt tag-derived Hermes agents from the registry/render parity guard ([a1e8b78](https://github.com/dryvist/ansible-proxmox-ai/commit/a1e8b789cd83bc98de214b9542013681b9f71ab0))
* **llm_router:** read the agent bearer by its real field name ([0455cd6](https://github.com/dryvist/ansible-proxmox-ai/commit/0455cd6563ef45aab710ae10a93df74453b784ab))
* **llm_router:** read the agent bearer by its real field name ([8c4395b](https://github.com/dryvist/ansible-proxmox-ai/commit/8c4395b3089644c4946d9982149673ed366aa576))

## [0.35.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.35.1...v0.35.2) (2026-08-28)


### Bug Fixes

* **hermes:** run hermes-studio on a pinned Node 24, not Debian's Node 20 ([#587](https://github.com/dryvist/ansible-proxmox-ai/issues/587)) ([a9afbf5](https://github.com/dryvist/ansible-proxmox-ai/commit/a9afbf537cd2f89ee070a63027ce455e47d0082c))
* **hermes:** run hermes-webui from its real entrypoint, supervised ([#588](https://github.com/dryvist/ansible-proxmox-ai/issues/588)) ([2c007b2](https://github.com/dryvist/ansible-proxmox-ai/commit/2c007b24970b34d0980a8216f866e984c67be0c6))

## [0.35.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.35.0...v0.35.1) (2026-08-28)


### Bug Fixes

* **hermes:** install hermes-studio with bun, at npm-independent paths ([#583](https://github.com/dryvist/ansible-proxmox-ai/issues/583)) ([a4778be](https://github.com/dryvist/ansible-proxmox-ai/commit/a4778beebf6ac8097525fa4fc2f1cbc54d4c6ad4))
* **hermes:** pin both companion UIs to versions that exist, at today's latest ([#581](https://github.com/dryvist/ansible-proxmox-ai/issues/581)) ([2738c79](https://github.com/dryvist/ansible-proxmox-ai/commit/2738c794bc625ab4b8715f1e1a3488e2e2f66d70))
* **hermes:** run hermes-studio as a forking unit with the port as an argument ([#582](https://github.com/dryvist/ansible-proxmox-ai/issues/582)) ([ec4fbe3](https://github.com/dryvist/ansible-proxmox-ai/commit/ec4fbe331a4b3ec5293e9f4e2f1adb790bd68f15))

## [0.35.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.34.0...v0.35.0) (2026-08-28)


### Features

* **hermes:** one login for every agent, plus the two popular third-party UIs ([#577](https://github.com/dryvist/ansible-proxmox-ai/issues/577)) ([f013049](https://github.com/dryvist/ansible-proxmox-ai/commit/f013049972e05986aed21d4e579318bea7031490))

## [0.34.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.33.0...v0.34.0) (2026-08-27)


### Features

* **llm_router:** caller-facing roles in the router database with an admin UI ([#558](https://github.com/dryvist/ansible-proxmox-ai/issues/558)) ([c599083](https://github.com/dryvist/ansible-proxmox-ai/commit/c599083132b0e2da070cddc3a1b51b05fd12e11c))


### Bug Fixes

* **hermes_agent:** raise cron aggregate wall clock 1800s -&gt; 2300s ([#556](https://github.com/dryvist/ansible-proxmox-ai/issues/556)) ([554e47b](https://github.com/dryvist/ansible-proxmox-ai/commit/554e47bfd98f0fd21ec3220dbcaccf2cb89fc870))
* **llm_router:** drop to the service user with runuser for prisma generation ([#566](https://github.com/dryvist/ansible-proxmox-ai/issues/566)) ([2473af0](https://github.com/dryvist/ansible-proxmox-ai/commit/2473af0836658eb138e7ae384c6824149d6322b7))
* **llm_router:** generate the prisma client as the service user ([#565](https://github.com/dryvist/ansible-proxmox-ai/issues/565)) ([cdf92d8](https://github.com/dryvist/ansible-proxmox-ai/commit/cdf92d842f7f7f6edc991b0b0474be91d716d1ad))
* **llm_router:** generate the prisma client before the database-backed proxy starts ([#564](https://github.com/dryvist/ansible-proxmox-ai/issues/564)) ([5d3c458](https://github.com/dryvist/ansible-proxmox-ai/commit/5d3c458c4a42d799148c68a6a0904de7267e36eb))
* **llm_router:** generate the prisma client on every router, not just one ([#568](https://github.com/dryvist/ansible-proxmox-ai/issues/568)) ([cb18b9e](https://github.com/dryvist/ansible-proxmox-ai/commit/cb18b9ea9dec627b65c6c0c43614bc19f05e28df))
* **llm_router:** sync the proxy schema into the database before first use ([#567](https://github.com/dryvist/ansible-proxmox-ai/issues/567)) ([706c699](https://github.com/dryvist/ansible-proxmox-ai/commit/706c69944404750ae603667d895b7484de993272))
* **security:** enable SSH host key checking ([#557](https://github.com/dryvist/ansible-proxmox-ai/issues/557)) ([3a7115b](https://github.com/dryvist/ansible-proxmox-ai/commit/3a7115bf41514dca248b777c026e2fdbc53ef298))

## [0.33.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.32.0...v0.33.0) (2026-08-23)


### Features

* **hermes_agent:** seed the self-audit self-correction cron job ([#549](https://github.com/dryvist/ansible-proxmox-ai/issues/549)) ([971b30a](https://github.com/dryvist/ansible-proxmox-ai/commit/971b30a8dba0314a2f58293f6b4dd48afc594bae))
* **hermes_agent:** watch the wired-memory ceiling ratio's trajectory ([#547](https://github.com/dryvist/ansible-proxmox-ai/issues/547)) ([997104e](https://github.com/dryvist/ansible-proxmox-ai/commit/997104e47e62db5116d1748763f73722f35a6f3b))
* **llm_router:** add a free hosted tier and a local GPU fallback leg ([#539](https://github.com/dryvist/ansible-proxmox-ai/issues/539)) ([1174999](https://github.com/dryvist/ansible-proxmox-ai/commit/117499903c91546acd9c65891317cdf3a3b8242f))
* **llm_router:** assert every advertised backend hostname resolves ([#541](https://github.com/dryvist/ansible-proxmox-ai/issues/541)) ([7c2f646](https://github.com/dryvist/ansible-proxmox-ai/commit/7c2f64620ce202190bd3e07cd5e4c7b1fabf5c84))
* **llm_router:** enable background health checks with swap-tier exclusion ([#542](https://github.com/dryvist/ansible-proxmox-ai/issues/542)) ([6cfd03c](https://github.com/dryvist/ansible-proxmox-ai/commit/6cfd03ccbae332efffeff323e9913bd578c3456c))
* **llm_router:** optional PostgreSQL backing store ([#538](https://github.com/dryvist/ansible-proxmox-ai/issues/538)) ([3950876](https://github.com/dryvist/ansible-proxmox-ai/commit/3950876d4c50bbe0fdc0079f1d846b72c3b0a00c))
* **openbao_secrets:** generate-if-absent seed for llm-router Redis password ([#543](https://github.com/dryvist/ansible-proxmox-ai/issues/543)) ([c5bc9ea](https://github.com/dryvist/ansible-proxmox-ai/commit/c5bc9ea5703ee89b44f3ddaa911ed6c5527e447a))


### Bug Fixes

* **hermes_agent:** correct the wired-trajectory sourcetype and open the gate ([#548](https://github.com/dryvist/ansible-proxmox-ai/issues/548)) ([5c86396](https://github.com/dryvist/ansible-proxmox-ai/commit/5c86396ea2e8808f6c65cb4ec3ea64e786d47d03))
* **hermes_agent:** make cron remove idempotent and cron-tick task name static ([#545](https://github.com/dryvist/ansible-proxmox-ai/issues/545)) ([80baf81](https://github.com/dryvist/ansible-proxmox-ai/commit/80baf81d772522637f5b9c2234903ad03684454e))
* **hermes_agent:** stop slack_sdk reconnect retries against a closed session ([#544](https://github.com/dryvist/ansible-proxmox-ai/issues/544)) ([f600106](https://github.com/dryvist/ansible-proxmox-ai/commit/f60010615bebcd6ac67f99ab97fb7d964a1a1cc7))

## [0.32.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.31.2...v0.32.0) (2026-08-22)


### Features

* prepare Langfuse v4 deployment ([5031d26](https://github.com/dryvist/ansible-proxmox-ai/commit/5031d2668086e0ea3a18a0fbaaa17aea956cede7))
* prepare Langfuse v4 deployment ([d51d9d2](https://github.com/dryvist/ansible-proxmox-ai/commit/d51d9d2945ba652fadeb518102e7a1798df6bb61))

## [0.31.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.31.1...v0.31.2) (2026-08-20)


### Bug Fixes

* **hermes_agent:** concatenate multi-line assertion in cron wall clock verify ([f8afa54](https://github.com/dryvist/ansible-proxmox-ai/commit/f8afa54edb0ce99695161147d595b2bd4653d92e))

## [0.31.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.31.0...v0.31.1) (2026-08-20)


### Bug Fixes

* **openbao_secrets:** provide sensible defaults for ai_api_key mount and prefix ([265c511](https://github.com/dryvist/ansible-proxmox-ai/commit/265c511139cc784d8a51a0a220fe8823066aae2a))

## [0.31.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.30.1...v0.31.0) (2026-08-17)


### Features

* **llm_router:** assert registry and rendered model_list agree both ways ([#481](https://github.com/dryvist/ansible-proxmox-ai/issues/481)) ([1698977](https://github.com/dryvist/ansible-proxmox-ai/commit/16989777f59195c81714c628d48c16a729fd0ca1))

## [0.30.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.30.0...v0.30.1) (2026-08-16)


### Bug Fixes

* **hermes_agent:** make cron goal mode actually invoke the judge ([#478](https://github.com/dryvist/ansible-proxmox-ai/issues/478)) ([55a2416](https://github.com/dryvist/ansible-proxmox-ai/commit/55a24164a79552c23e95c063663d32ab1e9b40a4))
* **inventory:** converge open-webui over direct ssh ([#479](https://github.com/dryvist/ansible-proxmox-ai/issues/479)) ([9183ca3](https://github.com/dryvist/ansible-proxmox-ai/commit/9183ca34f3c6c746281ebc58c57c104714a3da45))
* **llm_router:** address the vLLM backend at the apex, not the subdomain ([#476](https://github.com/dryvist/ansible-proxmox-ai/issues/476)) ([b5bf347](https://github.com/dryvist/ansible-proxmox-ai/commit/b5bf34742f7ec7d2ed3cc5ace307f204e63ee54d))
* **open_webui:** wait for readiness before the onboarding probe ([#480](https://github.com/dryvist/ansible-proxmox-ai/issues/480)) ([87295b4](https://github.com/dryvist/ansible-proxmox-ai/commit/87295b45214e455882f8f5dff3dd8521c30d7fae))
* **vllm:** enable auto tool choice so chat requests are accepted ([#477](https://github.com/dryvist/ansible-proxmox-ai/issues/477)) ([4ee8c3d](https://github.com/dryvist/ansible-proxmox-ai/commit/4ee8c3dc91fb0f01669ab2aee145ae51d1396544))

## [0.30.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.29.0...v0.30.0) (2026-08-15)


### Features

* **hermes_agent:** run selected cron jobs under the goal judge ([#472](https://github.com/dryvist/ansible-proxmox-ai/issues/472)) ([38ba221](https://github.com/dryvist/ansible-proxmox-ai/commit/38ba2218b938208af3decb7d242dca3ef5154bb8))
* **hermes_ui_docker:** wire the hermes-ui converge path ([#407](https://github.com/dryvist/ansible-proxmox-ai/issues/407)) ([7beea66](https://github.com/dryvist/ansible-proxmox-ai/commit/7beea665d3360c0f3df1ac624b7b6b4293bc2f51))


### Bug Fixes

* **hermes_agent,llm_router:** cron memory store, kanban stall diagnostics, resident fallback chain ([#448](https://github.com/dryvist/ansible-proxmox-ai/issues/448)) ([c54b336](https://github.com/dryvist/ansible-proxmox-ai/commit/c54b336631cf1c1d308b582c2f99104bc15b44f9))
* **vllm:** disable the FlashInfer sampler and guard the restart handler ([#471](https://github.com/dryvist/ansible-proxmox-ai/issues/471)) ([52288a8](https://github.com/dryvist/ansible-proxmox-ai/commit/52288a88119fe4a1f49844165b8bcf7cdd1724a0))
* **vllm:** drop the undefined ansible_managed reference in apt proxy content ([#468](https://github.com/dryvist/ansible-proxmox-ai/issues/468)) ([bb3130f](https://github.com/dryvist/ansible-proxmox-ai/commit/bb3130f48650fc5cb8340400874ad9bf1f9bf1b1))
* **vllm:** install libcuda1 as the guest NVIDIA userspace library ([#470](https://github.com/dryvist/ansible-proxmox-ai/issues/470)) ([05440e8](https://github.com/dryvist/ansible-proxmox-ai/commit/05440e85d175a0fab81f1f581b81d569c0a16f6a))
* **vllm:** send https apt sources direct rather than through the cache ([#469](https://github.com/dryvist/ansible-proxmox-ai/issues/469)) ([dca30a6](https://github.com/dryvist/ansible-proxmox-ai/commit/dca30a686c537165c2d9f85df8d5896c1fc635f5))

## [0.29.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.28.3...v0.29.0) (2026-08-15)


### Features

* **vllm:** serve the NVIDIA GPU guest with vLLM from official wheels ([#460](https://github.com/dryvist/ansible-proxmox-ai/issues/460)) ([c9b18c9](https://github.com/dryvist/ansible-proxmox-ai/commit/c9b18c97a3b066b5801c72d6cc3da36aa184f59a))


### Bug Fixes

* **hermes_agent:** install the Slack extra editable, as upstream requires ([#461](https://github.com/dryvist/ansible-proxmox-ai/issues/461)) ([d042854](https://github.com/dryvist/ansible-proxmox-ai/commit/d042854438be90e3fbbf7d8e96f6efe9a2b8af32))
* **inventory:** converge vLLM guests over ssh rather than pct exec ([#464](https://github.com/dryvist/ansible-proxmox-ai/issues/464)) ([c84d723](https://github.com/dryvist/ansible-proxmox-ai/commit/c84d723f3d37802e7408967343c2cbe9fb7278ac))
* **vllm:** route guest apt through the internal caching proxy ([#465](https://github.com/dryvist/ansible-proxmox-ai/issues/465)) ([1d8ca04](https://github.com/dryvist/ansible-proxmox-ai/commit/1d8ca047fdf70449f465b3c7574b482cc18c32ba))

## [0.28.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.28.2...v0.28.3) (2026-08-15)


### Bug Fixes

* **hermes_agent:** converge the app checkout to the pinned release every run ([#456](https://github.com/dryvist/ansible-proxmox-ai/issues/456)) ([6722995](https://github.com/dryvist/ansible-proxmox-ai/commit/6722995a95836f258b1211d207c037c3805b69cc))
* **llm_router:** cap in-flight admission on local deployments so excess queues ([#455](https://github.com/dryvist/ansible-proxmox-ai/issues/455)) ([59fe2f6](https://github.com/dryvist/ansible-proxmox-ai/commit/59fe2f6e400e4fbdbfdadb3478be4a92d87e202a))

## [0.28.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.28.1...v0.28.2) (2026-08-15)


### Bug Fixes

* **hermes_agent:** re-anchor pinned-source patches to current upstream ([#445](https://github.com/dryvist/ansible-proxmox-ai/issues/445)) ([9fc24b6](https://github.com/dryvist/ansible-proxmox-ai/commit/9fc24b6e20c1492d64b09307c07ff39284dab672))

## [0.28.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.28.0...v0.28.1) (2026-08-15)


### Bug Fixes

* **hermes_agent:** emit latency on the goal-judge call path ([#444](https://github.com/dryvist/ansible-proxmox-ai/issues/444)) ([915e225](https://github.com/dryvist/ansible-proxmox-ai/commit/915e2258577263166d85ecfcaff881a9a87aafc7))
* **hermes_agent:** log why the goal-judge availability probe declines ([#446](https://github.com/dryvist/ansible-proxmox-ai/issues/446)) ([87d4ead](https://github.com/dryvist/ansible-proxmox-ai/commit/87d4ead7ad8dddbb2414c4f313afc55e26ce915f))
* **llm_router:** warn when the escalation tier collapses onto the default ([#443](https://github.com/dryvist/ansible-proxmox-ai/issues/443)) ([b58744a](https://github.com/dryvist/ansible-proxmox-ai/commit/b58744adfbb6c913f58daf2f22a98ebc83f01dce))

## [0.28.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.27.0...v0.28.0) (2026-08-15)


### Features

* **docling:** route Open WebUI uploads through docling's VLM pipeline ([#435](https://github.com/dryvist/ansible-proxmox-ai/issues/435)) ([5fc3e07](https://github.com/dryvist/ansible-proxmox-ai/commit/5fc3e07081941b7d80ec501f6bf6b2cdbbd82b88))
* **hermes_agent:** register the grep.app MCP client ([#438](https://github.com/dryvist/ansible-proxmox-ai/issues/438)) ([edf2f2a](https://github.com/dryvist/ansible-proxmox-ai/commit/edf2f2a481eb4a4748331871d48bd69b98591556))


### Bug Fixes

* **agent_guest:** quote flow-mapping scalar containing a URL ([#437](https://github.com/dryvist/ansible-proxmox-ai/issues/437)) ([399670e](https://github.com/dryvist/ansible-proxmox-ai/commit/399670e79197beec7c191c030bf7358d5c01a7ea))
* **llm_router:** disable unservable registry entries, repoint escalation tier ([#436](https://github.com/dryvist/ansible-proxmox-ai/issues/436)) ([59fde70](https://github.com/dryvist/ansible-proxmox-ai/commit/59fde7047d5f0afc1e37247087af6a3e495ca882))
* **openbao_secrets:** warn loudly when --check makes OpenBao reads inert ([#434](https://github.com/dryvist/ansible-proxmox-ai/issues/434)) ([2fb540a](https://github.com/dryvist/ansible-proxmox-ai/commit/2fb540aa672959e4cd878dde42091fc14afba428))

## [0.27.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.26.0...v0.27.0) (2026-08-15)


### Features

* **llm_router:** move serving_role primary to the dense 27B ([#430](https://github.com/dryvist/ansible-proxmox-ai/issues/430)) ([530e82b](https://github.com/dryvist/ansible-proxmox-ai/commit/530e82bf860ac1a227ecd5d287c2c5df42ea6987))

## [0.26.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.25.0...v0.26.0) (2026-08-13)


### Features

* enable local Browser Use for Hermes ([#426](https://github.com/dryvist/ansible-proxmox-ai/issues/426)) ([ee88eb9](https://github.com/dryvist/ansible-proxmox-ai/commit/ee88eb93e7f63204992b1f68a008303bd41dd75f))
* **hermes_agent:** add browser tools and a configured web extract backend ([#420](https://github.com/dryvist/ansible-proxmox-ai/issues/420)) ([d4a9a91](https://github.com/dryvist/ansible-proxmox-ai/commit/d4a9a9151317e70ab3faedf3e0f7b80a70148c1d))


### Bug Fixes

* **hermes_agent:** store the version bare and derive the tag ([#424](https://github.com/dryvist/ansible-proxmox-ai/issues/424)) ([94c1a66](https://github.com/dryvist/ansible-proxmox-ai/commit/94c1a663ad24853ba22dd24dde001e0058477c85))
* **renovate:** restore dependency tracking for the hermes_agent pins ([#419](https://github.com/dryvist/ansible-proxmox-ai/issues/419)) ([4b1db12](https://github.com/dryvist/ansible-proxmox-ai/commit/4b1db12b599ebfc240e3ca1cbf5927664fb37ec3))
* **renovate:** restore the nix-hermes pin's own extractVersion ([#425](https://github.com/dryvist/ansible-proxmox-ai/issues/425)) ([de7efd7](https://github.com/dryvist/ansible-proxmox-ai/commit/de7efd75eaa529ff219072095439040c26def3dd))

## [0.25.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.24.3...v0.25.0) (2026-08-09)


### Features

* **hermes_agent:** add read-only github-maint profile and its review cron ([#401](https://github.com/dryvist/ansible-proxmox-ai/issues/401)) ([ca89afb](https://github.com/dryvist/ansible-proxmox-ai/commit/ca89afbcc43bc31140dd40c58db7e4f38652711a))
* **llm_router:** enable the cluster fallback leg for hermes-default ([#402](https://github.com/dryvist/ansible-proxmox-ai/issues/402)) ([78901c7](https://github.com/dryvist/ansible-proxmox-ai/commit/78901c7ad94af85719917b48726c301f771e6ea5))
* **openbao_secrets:** grant the local-llm domain the llm-router secret path ([#405](https://github.com/dryvist/ansible-proxmox-ai/issues/405)) ([776e8bc](https://github.com/dryvist/ansible-proxmox-ai/commit/776e8bcd197b104ec68facf4bdeaf266245249a4))


### Bug Fixes

* **codex_runner:** install sudo with the node toolchain ([#403](https://github.com/dryvist/ansible-proxmox-ai/issues/403)) ([df36726](https://github.com/dryvist/ansible-proxmox-ai/commit/df36726914f756968252e43aea674e35ee6b9d9d))
* **hermes_agent:** dedup posted reports and escalate repeat card failures in kanban digest ([#400](https://github.com/dryvist/ansible-proxmox-ai/issues/400)) ([b375eef](https://github.com/dryvist/ansible-proxmox-ai/commit/b375eefc625e55f7559cb9378e3b8d147c6ab656))
* **hermes_agent:** scope agent workload to the agent identity ([#410](https://github.com/dryvist/ansible-proxmox-ai/issues/410)) ([5c2b9c7](https://github.com/dryvist/ansible-proxmox-ai/commit/5c2b9c781a639d9cd279541f896ed18955bfba62))
* **hermes_agent:** scope Slack routing and dashboard identity vars to the agent identity ([#409](https://github.com/dryvist/ansible-proxmox-ai/issues/409)) ([1f219a5](https://github.com/dryvist/ansible-proxmox-ai/commit/1f219a595f547843a13a285cd9ba208a87292d09))
* **hermes_agent:** scope vikunja bridge opt-in to provisioned identities ([#404](https://github.com/dryvist/ansible-proxmox-ai/issues/404)) ([e8973d6](https://github.com/dryvist/ansible-proxmox-ai/commit/e8973d6d3b1630f7816a64a8b6060bf3f4ab5da2))
* **hermes_agent:** withdraw script-fed crons from agents that do not own them ([#411](https://github.com/dryvist/ansible-proxmox-ai/issues/411)) ([384f31d](https://github.com/dryvist/ansible-proxmox-ai/commit/384f31dae079da59964b5768dd8dbc1e7a21ae44))
* **llm_redis:** converge the shared spend store and name it from inventory ([#408](https://github.com/dryvist/ansible-proxmox-ai/issues/408)) ([3025100](https://github.com/dryvist/ansible-proxmox-ai/commit/3025100f3dc4f7e188ee094d9a5f555e5bab3edf))
* **llm_router:** scope the cluster fallback leg to wiring, not window state ([#406](https://github.com/dryvist/ansible-proxmox-ai/issues/406)) ([f539b86](https://github.com/dryvist/ansible-proxmox-ai/commit/f539b86dff7d7ac58b0d9844e82a5cd0fed8e667))

## [0.24.3](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.24.2...v0.24.3) (2026-08-07)


### Bug Fixes

* **molecule:** close the CI coverage hole and convert substring asserts to structural ([#388](https://github.com/dryvist/ansible-proxmox-ai/issues/388)) ([32c5e86](https://github.com/dryvist/ansible-proxmox-ai/commit/32c5e86d3a630b84e70767a6c1ff8a0515066437))

## [0.24.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.24.1...v0.24.2) (2026-08-07)


### Bug Fixes

* **renovate:** track the digest-pinned squid image ([#392](https://github.com/dryvist/ansible-proxmox-ai/issues/392)) ([b8d73e3](https://github.com/dryvist/ansible-proxmox-ai/commit/b8d73e363a63beb6cdb10eae27f0328b4a12a395))

## [0.24.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.24.0...v0.24.1) (2026-08-07)


### Bug Fixes

* **fabric_watchdog:** expose llm_router vars to the play with include_role public ([#386](https://github.com/dryvist/ansible-proxmox-ai/issues/386)) ([e36a58c](https://github.com/dryvist/ansible-proxmox-ai/commit/e36a58c670bd81049aea17635143640a48e8655b))
* **hermes_agent:** apply prefetch observability patches before the pinned-source assert ([#385](https://github.com/dryvist/ansible-proxmox-ai/issues/385)) ([900c672](https://github.com/dryvist/ansible-proxmox-ai/commit/900c6720ac55a3cffea9e10e025df080430fe71e))
* **hermes_ui:** workspace never started — wrong auth env var, found by running its molecule scenario ([#380](https://github.com/dryvist/ansible-proxmox-ai/issues/380)) ([a999b8c](https://github.com/dryvist/ansible-proxmox-ai/commit/a999b8c82e6fac62d00d241d960dc71f4ef0b466))
* **hermes:** preflight-assert derived cron names against the live crontab ([#387](https://github.com/dryvist/ansible-proxmox-ai/issues/387)) ([d9c0cfc](https://github.com/dryvist/ansible-proxmox-ai/commit/d9c0cfc663ecd05bcc81395cf5620200abcae646))
* **images:** pin the two images Renovate could never bump ([#384](https://github.com/dryvist/ansible-proxmox-ai/issues/384)) ([434271c](https://github.com/dryvist/ansible-proxmox-ai/commit/434271c99a6533b2156edf1f0daee0651e63c5d2))

## [0.24.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.23.2...v0.24.0) (2026-08-06)


### Features

* **dify:** resolve the protection key from the secret store and refuse an empty one ([#338](https://github.com/dryvist/ansible-proxmox-ai/issues/338)) ([90b96c4](https://github.com/dryvist/ansible-proxmox-ai/commit/90b96c49cfd23bbe56e1c0262882978fa2ab55d6))
* **docker:** journald logging driver for the seven AI Docker roles ([#371](https://github.com/dryvist/ansible-proxmox-ai/issues/371)) ([28d3c44](https://github.com/dryvist/ansible-proxmox-ai/commit/28d3c4450da1fb4754cb05bd1ab7365ac5b820f0))
* **fabric_watchdog:** alarm when an advertised serving path is unreachable ([#372](https://github.com/dryvist/ansible-proxmox-ai/issues/372)) ([2fc30c6](https://github.com/dryvist/ansible-proxmox-ai/commit/2fc30c648872e83f3b5d5b832905b790da786101))
* **hermes_agent:** add three board-health alarms to the kanban digest ([#363](https://github.com/dryvist/ansible-proxmox-ai/issues/363)) ([68e1eaa](https://github.com/dryvist/ansible-proxmox-ai/commit/68e1eaa6973fb8669eaff94a75818d9577834627))
* **hermes_agent:** gate the dashboard's auth-redirect over HTTP ([#354](https://github.com/dryvist/ansible-proxmox-ai/issues/354)) ([b9415fb](https://github.com/dryvist/ansible-proxmox-ai/commit/b9415fb9995c511537382303f9db15b33f81fa2f))
* **hermes_agent:** log the four silent exits in external-memory turn sync ([#374](https://github.com/dryvist/ansible-proxmox-ai/issues/374)) ([242606f](https://github.com/dryvist/ansible-proxmox-ai/commit/242606f204d2a9ee3579f6db37716626afb325ee))
* **hermes_agent:** operator schedule, outcome-split routing, profile seed ([#342](https://github.com/dryvist/ansible-proxmox-ai/issues/342)) ([853f848](https://github.com/dryvist/ansible-proxmox-ai/commit/853f8482cccc2891371ad731f6f679f5fdf9b3f8))
* **hermes_agent:** pin the nix-hermes bundle to v0.10.0 ([#343](https://github.com/dryvist/ansible-proxmox-ai/issues/343)) ([8b90576](https://github.com/dryvist/ansible-proxmox-ai/commit/8b9057642739721735074633f5bdb6427a04c4ed))
* **hermes_agent:** source the agent identity from the guest's own tag ([#351](https://github.com/dryvist/ansible-proxmox-ai/issues/351)) ([51541d8](https://github.com/dryvist/ansible-proxmox-ai/commit/51541d8ad551b92363a239a63edc986376947558))
* **hermes_ui:** add role deploying two web services in one Docker-in-LXC guest ([#377](https://github.com/dryvist/ansible-proxmox-ai/issues/377)) ([0d00421](https://github.com/dryvist/ansible-proxmox-ai/commit/0d004218281694c8e614c3bce0ee2d44e82ee497))
* **hermes:** absorb the two surviving cloud-routine jobs ([#378](https://github.com/dryvist/ansible-proxmox-ai/issues/378)) ([5c1384b](https://github.com/dryvist/ansible-proxmox-ai/commit/5c1384b0523429de45568576ab89a937638a8267))
* **llm_router:** back the OpenRouter spend ceiling with a shared store ([#320](https://github.com/dryvist/ansible-proxmox-ai/issues/320)) ([358ccb7](https://github.com/dryvist/ansible-proxmox-ai/commit/358ccb7fc111b03d42ba9a502202eb7c388c304c))


### Bug Fixes

* **hermes_agent:** bound the Restart=always loops and page when exhausted ([#346](https://github.com/dryvist/ansible-proxmox-ai/issues/346)) ([9383760](https://github.com/dryvist/ansible-proxmox-ai/commit/93837605625a857371350680643d5a813a65913e))
* **hermes_agent:** build and locate the dashboard frontend bundle ([#350](https://github.com/dryvist/ansible-proxmox-ai/issues/350)) ([9fe4932](https://github.com/dryvist/ansible-proxmox-ai/commit/9fe49329a7c1699782401b2223546480cf4d9110))
* **hermes_agent:** compare the dashboard redirect path, not the raw header ([#376](https://github.com/dryvist/ansible-proxmox-ai/issues/376)) ([efd4cbd](https://github.com/dryvist/ansible-proxmox-ai/commit/efd4cbdfc2b8fbaed365f682c71c7d2f2a6f0035))
* **hermes_agent:** cut repeated and unreadable Slack output ([#331](https://github.com/dryvist/ansible-proxmox-ai/issues/331)) ([14be52c](https://github.com/dryvist/ansible-proxmox-ai/commit/14be52c2c3d41a15b2e83b2f13ca24130dfce623))
* **hermes_agent:** one goal turn budget for the board, no per-card raise ([#340](https://github.com/dryvist/ansible-proxmox-ai/issues/340)) ([14e51c7](https://github.com/dryvist/ansible-proxmox-ai/commit/14e51c7591a14768caafa5ebb4ea7a826959b280))
* **hermes_agent:** raise goal-judge timeout to cover measured tail latency ([#369](https://github.com/dryvist/ansible-proxmox-ai/issues/369)) ([adcda87](https://github.com/dryvist/ansible-proxmox-ai/commit/adcda87740bbfc370bbea8d884b2576b11b837e1))
* **hermes_agent:** reap a stale-reclaimed worker's process group, not just its PID ([#368](https://github.com/dryvist/ansible-proxmox-ai/issues/368)) ([e2f3641](https://github.com/dryvist/ansible-proxmox-ai/commit/e2f364169f97339831ebc052fe584cc0fff11525))
* **hermes_agent:** reap a timed-out worker's process group, not just its PID ([#366](https://github.com/dryvist/ansible-proxmox-ai/issues/366)) ([34e6f7f](https://github.com/dryvist/ansible-proxmox-ai/commit/34e6f7f726c2c66cbb3bc42bfcb9ed784d40b19a))
* **hermes_agent:** reconcile a paused fleet instead of only edge-resuming ([#347](https://github.com/dryvist/ansible-proxmox-ai/issues/347)) ([0e6d7c9](https://github.com/dryvist/ansible-proxmox-ai/commit/0e6d7c957cae4dd4e9131f6ccf5c173e391c9efa))
* **hermes_agent:** revert client-side retry backoff overrides ([#362](https://github.com/dryvist/ansible-proxmox-ai/issues/362)) ([41ee76a](https://github.com/dryvist/ansible-proxmox-ai/commit/41ee76a76f19b208f4ddf863f6be37327975c102))
* **hermes_agent:** stop bounded card failures becoming permanent blocks ([#332](https://github.com/dryvist/ansible-proxmox-ai/issues/332)) ([17b9594](https://github.com/dryvist/ansible-proxmox-ai/commit/17b95942d2e53539a47a908e4b57726eedcc8bdf))
* **hermes_agent:** stop Hindsight prefetch losing 85% of memory recalls ([#353](https://github.com/dryvist/ansible-proxmox-ai/issues/353)) ([384c6b9](https://github.com/dryvist/ansible-proxmox-ai/commit/384c6b99e05043f0c3e3b952af8e83bbd3b13821))
* **hermes_agent:** stop the hourly agentic-card collision on minute :00 ([#344](https://github.com/dryvist/ansible-proxmox-ai/issues/344)) ([60afced](https://github.com/dryvist/ansible-proxmox-ai/commit/60afced5184580fb9aa74dcbc71e3700a9680135))
* **hermes_agent:** verify the pinned-source patches reach the running code ([#352](https://github.com/dryvist/ansible-proxmox-ai/issues/352)) ([dc91ab4](https://github.com/dryvist/ansible-proxmox-ai/commit/dc91ab4062e5e3084289b151a18ab8702bffb68a))
* **hermes_agent:** verify watchdog pause from the board, widen its fleet ([#339](https://github.com/dryvist/ansible-proxmox-ai/issues/339)) ([b234e2a](https://github.com/dryvist/ansible-proxmox-ai/commit/b234e2a340fe31c574c151892f13f489c0f3162e))
* **hermes_agent:** widen brain-watchdog probe cadence to cut backend demand ([#370](https://github.com/dryvist/ansible-proxmox-ai/issues/370)) ([faf862e](https://github.com/dryvist/ansible-proxmox-ai/commit/faf862e606976368a24fb160134b44d8a67da3fb))
* **inventory:** derive ssh-container guests from tofu tags ([#361](https://github.com/dryvist/ansible-proxmox-ai/issues/361)) ([c82b4d4](https://github.com/dryvist/ansible-proxmox-ai/commit/c82b4d4654dd77e612b4593338f0ff0030b05cdd))
* **llm_router:** derive the cluster fallback chain from leg availability ([#365](https://github.com/dryvist/ansible-proxmox-ai/issues/365)) ([8bb5f81](https://github.com/dryvist/ansible-proxmox-ai/commit/8bb5f8158e73bdf94a0dd068bb9db6b8edeea66a))
* **otel:** point trace producers at the receiver that still exists ([#349](https://github.com/dryvist/ansible-proxmox-ai/issues/349)) ([9027c03](https://github.com/dryvist/ansible-proxmox-ai/commit/9027c03832cd4f114ed5beadc1b325ff84b567b8))
* **tests:** derive expected servable set from the cluster-leg toggle ([#379](https://github.com/dryvist/ansible-proxmox-ai/issues/379)) ([d64159c](https://github.com/dryvist/ansible-proxmox-ai/commit/d64159c7251427bfecb6e9f120de82ec9a844c51))
* **watchdogs:** classify saturation as busy, not down ([#345](https://github.com/dryvist/ansible-proxmox-ai/issues/345)) ([b9c95f8](https://github.com/dryvist/ansible-proxmox-ai/commit/b9c95f849360dd82ba5f7a14c0c1d14fd06bb4a8))

## [0.23.2](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.23.1...v0.23.2) (2026-08-04)


### Bug Fixes

* **llama_cpp:** gate the restart handler on the serve toggle ([#333](https://github.com/dryvist/ansible-proxmox-ai/issues/333)) ([313e455](https://github.com/dryvist/ansible-proxmox-ai/commit/313e455f045733b2ba475c2581a9c2d325f64f67))

## [0.23.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.23.0...v0.23.1) (2026-08-03)


### Bug Fixes

* **hermes_agent:** emit the routing channel ids into the runtime env ([#325](https://github.com/dryvist/ansible-proxmox-ai/issues/325)) ([ee07aea](https://github.com/dryvist/ansible-proxmox-ai/commit/ee07aea788af5c3974ada0e314cb38b7a8ba2cc1))
* remove host and address literals from a public repo ([#322](https://github.com/dryvist/ansible-proxmox-ai/issues/322)) ([6b8bae9](https://github.com/dryvist/ansible-proxmox-ai/commit/6b8bae9c3713883453ff641c0b93d70d1f1e15d4))

## [0.23.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.22.1...v0.23.0) (2026-08-02)


### ⚠ BREAKING CHANGES

* **llm_router:** registry-generated OpenRouter allowlist and published alias contract ([#315](https://github.com/dryvist/ansible-proxmox-ai/issues/315))

### Features

* **llm_router:** registry-generated OpenRouter allowlist and published alias contract ([#315](https://github.com/dryvist/ansible-proxmox-ai/issues/315)) ([4455cba](https://github.com/dryvist/ansible-proxmox-ai/commit/4455cbafaa857ad7bbfcdeb365303f9c18a4ef21))

## [0.22.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.22.0...v0.22.1) (2026-08-02)


### Bug Fixes

* **hermes:** resolve the Vikunja bridge token bao-first ([#286](https://github.com/dryvist/ansible-proxmox-ai/issues/286)) ([023bc93](https://github.com/dryvist/ansible-proxmox-ai/commit/023bc93ffcc212d2e78a25c81bbb9d73f5d93cee))

## [0.22.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.21.1...v0.22.0) (2026-08-02)


### Features

* **hermes_agent:** lift fleet-health off the throughput throttle ([#305](https://github.com/dryvist/ansible-proxmox-ai/issues/305)) ([179d71c](https://github.com/dryvist/ansible-proxmox-ai/commit/179d71c639942047b89825604d2df5bc2d66925c))


### Bug Fixes

* **inventory:** resolve ai_llm_concurrency when the artifact predates the constant ([#302](https://github.com/dryvist/ansible-proxmox-ai/issues/302)) ([c673e2d](https://github.com/dryvist/ansible-proxmox-ai/commit/c673e2d64dfb27c835d48e265bb8af3516267384))

## [0.21.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.21.0...v0.21.1) (2026-08-02)


### Bug Fixes

* **hermes_agent:** close five wiring gaps degrading Hermes output ([#292](https://github.com/dryvist/ansible-proxmox-ai/issues/292)) ([7ae5116](https://github.com/dryvist/ansible-proxmox-ai/commit/7ae5116d3b321839d9c6efa0c52809d69010f5eb))
* **hermes:** re-enable the brain-health watchdog ([#296](https://github.com/dryvist/ansible-proxmox-ai/issues/296)) ([41468a8](https://github.com/dryvist/ansible-proxmox-ai/commit/41468a877eae36515241934a996c8b1981fb8d61))

## [0.21.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.20.0...v0.21.0) (2026-08-02)


### Features

* **agentgateway:** add the Nautobot IPAM/DCIM MCP route ([#291](https://github.com/dryvist/ansible-proxmox-ai/issues/291)) ([51ae3a8](https://github.com/dryvist/ansible-proxmox-ai/commit/51ae3a8c7b49c102e240d8cdf090252b6ab3aacc))
* **hermes:** add Hindsight to fabric_watchdog and document silent memory-failure paths ([#275](https://github.com/dryvist/ansible-proxmox-ai/issues/275)) ([eb729c8](https://github.com/dryvist/ansible-proxmox-ai/commit/eb729c87eba914cbff25eb07df343ce71c66cef4))
* **hermes:** make the news scout real — working search, interest-aware suggestions ([4f721d5](https://github.com/dryvist/ansible-proxmox-ai/commit/4f721d508f5c63f47a7163974f07da887071d67d))


### Bug Fixes

* **hermes_agent:** assert a profile with the Splunk skill declares the splunk MCP ([#288](https://github.com/dryvist/ansible-proxmox-ai/issues/288)) ([8dd900a](https://github.com/dryvist/ansible-proxmox-ai/commit/8dd900a6db905027526f8565cc0f221fb14d2141))
* **hermes:** audit the kanban/direct-cron fleet, fix a dangling memory-key bug ([#294](https://github.com/dryvist/ansible-proxmox-ai/issues/294)) ([7da704a](https://github.com/dryvist/ansible-proxmox-ai/commit/7da704a75580aeb6fd1557760141cdf9e135eccc))
* **hermes:** close the interactive Slack toolset gap in H-17 policy ([4454117](https://github.com/dryvist/ansible-proxmox-ai/commit/44541178590404b90d147e0d9692579ec7e9b29b))
* **hermes:** fail the converge when the delivered Splunk MCP token cannot authenticate ([b6f8c34](https://github.com/dryvist/ansible-proxmox-ai/commit/b6f8c3464fdd5cdbc1960923374389374bbad42b))
* **hermes:** hand the app-seeding card its endpoints instead of letting it invent them ([d690b18](https://github.com/dryvist/ansible-proxmox-ai/commit/d690b1879ca6f36a92535e771c43424395097f67))
* **hermes:** split Slack routing into four channels by observation path ([#274](https://github.com/dryvist/ansible-proxmox-ai/issues/274)) ([c3aae40](https://github.com/dryvist/ansible-proxmox-ai/commit/c3aae40d4293adff185b3658d243ab09ef1c9b73))
* **hermes:** stop judge errors from burning kanban goal turns ([#277](https://github.com/dryvist/ansible-proxmox-ai/issues/277)) ([b8d8232](https://github.com/dryvist/ansible-proxmox-ai/commit/b8d823244cb7bbddfe6ab6697d011a7cd5df8fa3))
* **inventory:** add llm-router-1/2/3 to the ssh-override guest list ([#285](https://github.com/dryvist/ansible-proxmox-ai/issues/285)) ([0caa77b](https://github.com/dryvist/ansible-proxmox-ai/commit/0caa77b18f086787de96eb79e0905c2fb45c77cf))
* **inventory:** add per-guest ssh override for LXC converges ([#278](https://github.com/dryvist/ansible-proxmox-ai/issues/278)) ([98eddee](https://github.com/dryvist/ansible-proxmox-ai/commit/98eddeed0c3de4e9fe2f69dfbd1c9f8dd720bd4e))
* **inventory:** derive ai_llm_concurrency from tofu_data instead of a literal ([#293](https://github.com/dryvist/ansible-proxmox-ai/issues/293)) ([d3128c2](https://github.com/dryvist/ansible-proxmox-ai/commit/d3128c2ba782817d64fa5a33785399b1413d887a))
* **llm_router:** give hermes-default automatic failover to the cluster brain ([aface19](https://github.com/dryvist/ansible-proxmox-ai/commit/aface1993eb7168066203b475a5a055fdc859cb1))
* **llm_router:** give the liveness wait a budget that fits actual startup ([7c1366d](https://github.com/dryvist/ansible-proxmox-ai/commit/7c1366d3ac3b91f73503796f4d8755187c18be39))
* **scripts:** add run-ansible.sh SSH-CA wrapper ([#290](https://github.com/dryvist/ansible-proxmox-ai/issues/290)) ([56330c4](https://github.com/dryvist/ansible-proxmox-ai/commit/56330c44b5a7c22637c9ea27e9d140e8a116e51a))

## [0.20.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.19.0...v0.20.0) (2026-07-30)


### Features

* **agent_guest:** bound the repo field and job resources; record why ([#262](https://github.com/dryvist/ansible-proxmox-ai/issues/262)) ([b185763](https://github.com/dryvist/ansible-proxmox-ai/commit/b1857639afb34fbec15bbd99b46cac796bfc16cd))

## [0.19.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.18.0...v0.19.0) (2026-07-30)


### Features

* **agent_guest:** migrate the third CLI from gemini-cli to agy ([#245](https://github.com/dryvist/ansible-proxmox-ai/issues/245)) ([#246](https://github.com/dryvist/ansible-proxmox-ai/issues/246)) ([0cdc1b8](https://github.com/dryvist/ansible-proxmox-ai/commit/0cdc1b8fd1e8db5fd4794f4a02d3ae2b8d5d4f66))
* **agent_guest:** pooled autonomous agent role — ai_runner successor ([#226](https://github.com/dryvist/ansible-proxmox-ai/issues/226)) ([4a5ca12](https://github.com/dryvist/ansible-proxmox-ai/commit/4a5ca12a94751e3f41a1f08548026850e12e3a43))
* **hermes_agent:** report error signatures, gate the kanban digest's quiet posts ([#228](https://github.com/dryvist/ansible-proxmox-ai/issues/228)) ([2c36c93](https://github.com/dryvist/ansible-proxmox-ai/commit/2c36c93d1d2f534b542cc6aae9c242eaae7114d4))
* **hermes:** give the splunk-admin domain its own channel, inert until created ([#257](https://github.com/dryvist/ansible-proxmox-ai/issues/257)) ([9e9f28a](https://github.com/dryvist/ansible-proxmox-ai/commit/9e9f28a7c15b4b4a3dc4cbbaf5cb895ac704a11b))
* **hermes:** make the heartbeat the quiet-day log of record, every 4h ([#249](https://github.com/dryvist/ansible-proxmox-ai/issues/249)) ([6fd76eb](https://github.com/dryvist/ansible-proxmox-ai/commit/6fd76eb06b5bfd141a63c0a7139db8378cd609a6))
* **squid:** forward-proxy role and agent-guest proxy wiring ([#229](https://github.com/dryvist/ansible-proxmox-ai/issues/229)) ([3ddfdb7](https://github.com/dryvist/ansible-proxmox-ai/commit/3ddfdb7fef80d50dcfa156e1e8989c1a27bd637e))


### Bug Fixes

* **agent_guest:** become via su — stock Debian ships no sudo ([#237](https://github.com/dryvist/ansible-proxmox-ai/issues/237)) ([438dcd1](https://github.com/dryvist/ansible-proxmox-ai/commit/438dcd16bfaa48aef73b7d51d1ccae326ca806f2))
* **agent_guest:** create the systemd drop-in directory before templating ([#231](https://github.com/dryvist/ansible-proxmox-ai/issues/231)) ([827dee7](https://github.com/dryvist/ansible-proxmox-ai/commit/827dee714b59fcfb373209222f16944a65e42602))
* **agent_guest:** drop ansible_managed from the gitleaks hook copy task ([#234](https://github.com/dryvist/ansible-proxmox-ai/issues/234)) ([e5049d5](https://github.com/dryvist/ansible-proxmox-ai/commit/e5049d59a919690b3ccaf9a22d93369661bab4c4))
* **agent_guest:** gemini settings — drop invalid yolo enum, pin auth type ([#244](https://github.com/dryvist/ansible-proxmox-ai/issues/244)) ([b4ba8bc](https://github.com/dryvist/ansible-proxmox-ai/commit/b4ba8bc276f3536c768dc389d47031d727426bac))
* **agent_guest:** move pool-return to its own play — never-tag inheritance ([#242](https://github.com/dryvist/ansible-proxmox-ai/issues/242)) ([55019f5](https://github.com/dryvist/ansible-proxmox-ai/commit/55019f5ef5077cb82de3dcf24d59f9c4bc4ce9ed))
* **agent_guest:** render the proxy drop-ins with template, not copy ([#230](https://github.com/dryvist/ansible-proxmox-ai/issues/230)) ([b51c489](https://github.com/dryvist/ansible-proxmox-ai/commit/b51c4892e6ae0f8212c3bf4dcb46683b8b37cf86))
* **agent_guest:** set su via task var — connection vars outrank keywords ([#238](https://github.com/dryvist/ansible-proxmox-ai/issues/238)) ([b155d1c](https://github.com/dryvist/ansible-proxmox-ai/commit/b155d1c87beb132aa153b3dfd88931266bebe907))
* **agent_guest:** su -s /bin/sh for the nologin cribl user ([#241](https://github.com/dryvist/ansible-proxmox-ai/issues/241)) ([036d66c](https://github.com/dryvist/ansible-proxmox-ai/commit/036d66c86f5870ca497a1f1250e0028dabbea7dd))
* **agent_guest:** use Cribl's rolling latest URL — the versioned layout 404s ([#240](https://github.com/dryvist/ansible-proxmox-ai/issues/240)) ([18640ec](https://github.com/dryvist/ansible-proxmox-ai/commit/18640ec2a31386dd825a5ba6c5d0f5fc30c26964))
* **hermes:** CRITICAL anomaly alerts reach #hermes-all, not just the DM ([#255](https://github.com/dryvist/ansible-proxmox-ai/issues/255)) ([39c6d09](https://github.com/dryvist/ansible-proxmox-ai/commit/39c6d094bbd827a7e977d3852580f48cf8273909))
* **hermes:** gate digest failures through the day ledger, and announce recovery ([#248](https://github.com/dryvist/ansible-proxmox-ai/issues/248)) ([297a52b](https://github.com/dryvist/ansible-proxmox-ai/commit/297a52b6dc2bfe7e7800aa0d180961cfce5aa610))
* **hermes:** make #hermes-all the log of record structurally, not by coincidence ([#256](https://github.com/dryvist/ansible-proxmox-ai/issues/256)) ([88387c7](https://github.com/dryvist/ansible-proxmox-ai/commit/88387c72e80c3edab27f8b7ec272faef39df3be2))
* **hermes:** stop citing a completion gate that does not exist ([#250](https://github.com/dryvist/ansible-proxmox-ai/issues/250)) ([4ed7370](https://github.com/dryvist/ansible-proxmox-ai/commit/4ed737067802450a95ebde7aa43658b145069aeb))
* **hermes:** verify every pinned-source patch, not just the goal-mode ones ([#253](https://github.com/dryvist/ansible-proxmox-ai/issues/253)) ([d7fe007](https://github.com/dryvist/ansible-proxmox-ai/commit/d7fe007839f57227eccece3182950477550612c6))
* **llm_router:** point every consumer alias at a model the host will serve ([#233](https://github.com/dryvist/ansible-proxmox-ai/issues/233)) ([e5f30f9](https://github.com/dryvist/ansible-proxmox-ai/commit/e5f30f971a7fd7602771beffb1d5598a1ab4ddec))
* **squid:** allow agy's eligibility-check host ([#258](https://github.com/dryvist/ansible-proxmox-ai/issues/258)) ([f9de523](https://github.com/dryvist/ansible-proxmox-ai/commit/f9de523d9055bd983e7e26ba699daf01448ef923))
* **squid:** allow cdn.cribl.io — the transcript-shipping Edge downloads from it ([#239](https://github.com/dryvist/ansible-proxmox-ai/issues/239)) ([eaf34c2](https://github.com/dryvist/ansible-proxmox-ai/commit/eaf34c20706befe4f70984076d9f91825fd6f7ae))
* **squid:** allow platform.claude.com — the claude OAuth refresh endpoint ([#243](https://github.com/dryvist/ansible-proxmox-ai/issues/243)) ([bd90c58](https://github.com/dryvist/ansible-proxmox-ai/commit/bd90c582f5881f051b8134dc08cd0215082ea596))
* **squid:** allow the githubusercontent asset CDN by wildcard ([#232](https://github.com/dryvist/ansible-proxmox-ai/issues/232)) ([e5f524f](https://github.com/dryvist/ansible-proxmox-ai/commit/e5f524f44d5c06a9dfb699f6422b84e812997f8c))

## [0.18.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.17.0...v0.18.0) (2026-07-27)


### Features

* **hermes_agent:** enable the Vikunja bridge on this estate ([#220](https://github.com/dryvist/ansible-proxmox-ai/issues/220)) ([ba5b6d9](https://github.com/dryvist/ansible-proxmox-ai/commit/ba5b6d9e8a4a5fc3b1a265fd9f4d09be984ad400))
* **hermes_agent:** Vikunja write bridge + regenerated cron-fleet docs ([#218](https://github.com/dryvist/ansible-proxmox-ai/issues/218)) ([65ee7d5](https://github.com/dryvist/ansible-proxmox-ai/commit/65ee7d577bdc7d3ae7df0b00a0221287b325a451))


### Bug Fixes

* **hermes_agent,codex_runner:** stop apt cache refresh gating converge ([#221](https://github.com/dryvist/ansible-proxmox-ai/issues/221)) ([45c7ef4](https://github.com/dryvist/ansible-proxmox-ai/commit/45c7ef476d3fd187624979ad28a98210a5fc87a2))
* **hermes_agent:** gate splunk-status-digest's quiet posts behind a heartbeat ([#215](https://github.com/dryvist/ansible-proxmox-ai/issues/215)) ([7314d16](https://github.com/dryvist/ansible-proxmox-ai/commit/7314d16f4533d782cb222991c1f63b98bb8c778a))
* **hermes_agent:** pin the prompt catalog to the operator-summary fabrication fix ([#213](https://github.com/dryvist/ansible-proxmox-ai/issues/213)) ([af00aa9](https://github.com/dryvist/ansible-proxmox-ai/commit/af00aa92ebd38191d6c5a285ed968384f76defa8))
* **hermes_agent:** run the Splunk status digest on waking hours only ([#217](https://github.com/dryvist/ansible-proxmox-ai/issues/217)) ([efcaa5d](https://github.com/dryvist/ansible-proxmox-ai/commit/efcaa5d0cc2e809e086697654bd09ec1020997f7))
* **ollama:** derive num_parallel from the single concurrency source ([#212](https://github.com/dryvist/ansible-proxmox-ai/issues/212)) ([513cc4c](https://github.com/dryvist/ansible-proxmox-ai/commit/513cc4c1281ea47a96ff3a1da883db6fec2200f2))

## [0.17.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.16.0...v0.17.0) (2026-07-25)


### Features

* **hermes_agent:** add splunk-admin and homelab-admin operating profiles ([#203](https://github.com/dryvist/ansible-proxmox-ai/issues/203)) ([8ddec81](https://github.com/dryvist/ansible-proxmox-ai/commit/8ddec8195273c6b1d37cd702387018d271637764))
* **hermes_agent:** master Kanban digest, full-report cards, retire the 6-hourly fabric cron ([#202](https://github.com/dryvist/ansible-proxmox-ai/issues/202)) ([a2b4d75](https://github.com/dryvist/ansible-proxmox-ai/commit/a2b4d75986bd5858f479d4d0edffd16a0d7b29da))


### Bug Fixes

* **hermes_agent:** watchdog probes the router alias, not a physical id ([#197](https://github.com/dryvist/ansible-proxmox-ai/issues/197)) ([d9c4f72](https://github.com/dryvist/ansible-proxmox-ai/commit/d9c4f729e2d76ac8e4985b820057fab5a751318d))

## [0.16.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.15.0...v0.16.0) (2026-07-25)


### Features

* **hermes_agent:** escalate to host and sourcetype rollups before going quiet ([#192](https://github.com/dryvist/ansible-proxmox-ai/issues/192)) ([6157b9c](https://github.com/dryvist/ansible-proxmox-ai/commit/6157b9c7280507d287e055cd21851e676f49ec18))
* **hermes_agent:** hourly Splunk digest carries real per-run deltas ([#177](https://github.com/dryvist/ansible-proxmox-ai/issues/177)) ([c7f923b](https://github.com/dryvist/ansible-proxmox-ai/commit/c7f923bb4d896e6cf1e786edd7b2517d93e1089e))
* **hermes_agent:** operator Kanban board over the agent task store ([#179](https://github.com/dryvist/ansible-proxmox-ai/issues/179)) ([c690c13](https://github.com/dryvist/ansible-proxmox-ai/commit/c690c1399b325e2e4bafc3ed9730b3ce5b2b02b4))
* **hermes_agent:** per-day novelty gate so every digest run reports something new ([#183](https://github.com/dryvist/ansible-proxmox-ai/issues/183)) ([39a962c](https://github.com/dryvist/ansible-proxmox-ai/commit/39a962ccbd5d4dabe10fbb2bf4a7b44677beb7da))
* **hermes_agent:** retire the agentic anomaly hunt as duplicative ([#190](https://github.com/dryvist/ansible-proxmox-ai/issues/190)) ([60ced86](https://github.com/dryvist/ansible-proxmox-ai/commit/60ced86315070e9992bfe01491e2c65a50b46a32))
* **hermes_agent:** script-fed security lens; triage digests are config now ([#188](https://github.com/dryvist/ansible-proxmox-ai/issues/188)) ([98fefdf](https://github.com/dryvist/ansible-proxmox-ai/commit/98fefdfb92d0ac27e08152f4a2846599d345c122))


### Bug Fixes

* **fabric_watchdog:** pin alert channel instead of falling back to a DM ([#176](https://github.com/dryvist/ansible-proxmox-ai/issues/176)) ([fa4ac0e](https://github.com/dryvist/ansible-proxmox-ai/commit/fa4ac0ea41c9f2a749b0fa85df346f8db154f3d0))
* **hermes_agent:** never deliver tool-call markup; script-fed error triage ([#186](https://github.com/dryvist/ansible-proxmox-ai/issues/186)) ([081f4eb](https://github.com/dryvist/ansible-proxmox-ai/commit/081f4ebe836665f027695f337bdea62f507a3144))
* **hermes_agent:** pin prompts to the error-triage tool-call-leak fix ([#174](https://github.com/dryvist/ansible-proxmox-ai/issues/174)) ([ae43e17](https://github.com/dryvist/ansible-proxmox-ai/commit/ae43e1729ab7b7236ff9670edb7ba348ab4a43ff))
* **hermes_agent:** pin prompts to the two-more-digests leak fix ([#178](https://github.com/dryvist/ansible-proxmox-ai/issues/178)) ([2da36f9](https://github.com/dryvist/ansible-proxmox-ai/commit/2da36f90ecaf76fdb840be95352123932c001599))
* **hermes_agent:** stop watching superseded index `network` ([#191](https://github.com/dryvist/ansible-proxmox-ai/issues/191)) ([ba86b22](https://github.com/dryvist/ansible-proxmox-ai/commit/ba86b22ed40bde0120b42cd1dbb2b8c6e35c5ad6))
* **hermes:** pause the v2 agentic crons during a cluster window ([#198](https://github.com/dryvist/ansible-proxmox-ai/issues/198)) ([02ea533](https://github.com/dryvist/ansible-proxmox-ai/commit/02ea533716f467699d2faa303fde3319b134a39a))
* **llm_router:** absorb serving-tier 429s instead of failing the caller ([#175](https://github.com/dryvist/ansible-proxmox-ai/issues/175)) ([8b1b62a](https://github.com/dryvist/ansible-proxmox-ai/commit/8b1b62aefe709f54c9f63287be2feca9c415d094))
* **llm_router:** roll pool restarts one member at a time ([#185](https://github.com/dryvist/ansible-proxmox-ai/issues/185)) ([2cda54c](https://github.com/dryvist/ansible-proxmox-ai/commit/2cda54c6b06b9ca1a7bcbfafb1219722b0c6232c))

## [0.15.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.14.0...v0.15.0) (2026-07-24)


### Features

* **ai_runner:** add headless AI job-runner role ([#160](https://github.com/dryvist/ansible-proxmox-ai/issues/160)) ([5d13e42](https://github.com/dryvist/ansible-proxmox-ai/commit/5d13e42be110a39bd2b103fd0084d421df1dd7d6))
* **fabric_watchdog:** minutes-level MCP-fabric + LLM outage detection with Slack transition alerts ([#168](https://github.com/dryvist/ansible-proxmox-ai/issues/168)) ([c26adef](https://github.com/dryvist/ansible-proxmox-ai/commit/c26adef48f9fe587194852690b338900d2972c27))
* **hermes_agent:** declarative agentic direct-deliver digest crons ([#169](https://github.com/dryvist/ansible-proxmox-ai/issues/169)) ([0601cbc](https://github.com/dryvist/ansible-proxmox-ai/commit/0601cbc51a06961ae34b3a7b7fa4443c35e66965))
* **hermes_agent:** script-fed Splunk digest (no LLM in the fact path) ([#167](https://github.com/dryvist/ansible-proxmox-ai/issues/167)) ([86d6a33](https://github.com/dryvist/ansible-proxmox-ai/commit/86d6a334429e846a185a159e119360e9846defbc))


### Bug Fixes

* **hermes_agent:** make live budget + enqueuer-throttle patches declarative ([#162](https://github.com/dryvist/ansible-proxmox-ai/issues/162)) ([ea8a4ce](https://github.com/dryvist/ansible-proxmox-ai/commit/ea8a4cebed37da36f8953bada8047ca60cde4dbb))
* **hermes_agent:** manage zammad-auto-close from .env, drop orphan scripts ([#164](https://github.com/dryvist/ansible-proxmox-ai/issues/164)) ([ff30608](https://github.com/dryvist/ansible-proxmox-ai/commit/ff306085d91e4e65a94576792ad912e8318c034a))
* **hermes_agent:** worker-call timeout, spawn-race clarity, judge evidence contract ([#166](https://github.com/dryvist/ansible-proxmox-ai/issues/166)) ([3b0c332](https://github.com/dryvist/ansible-proxmox-ai/commit/3b0c332623d5d2ee2fd283f9ab265cf6d5a7911b))
* **hermes:** default vikunja MCP pointer off until its gateway route is live ([#161](https://github.com/dryvist/ansible-proxmox-ai/issues/161)) ([64bfb4f](https://github.com/dryvist/ansible-proxmox-ai/commit/64bfb4fb2c33dd95d63bda2c043d318f6fe5516d))

## [0.14.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.13.1...v0.14.0) (2026-07-23)


### Features

* **agentgateway:** wire read-only Vikunja MCP at the gateway; Hermes pointer ([#157](https://github.com/dryvist/ansible-proxmox-ai/issues/157)) ([bec499e](https://github.com/dryvist/ansible-proxmox-ai/commit/bec499ed72254b74fe155e8479bef679d1387522))
* **roles:** add harbor AI evaluation framework to agent and LLM container roles ([#153](https://github.com/dryvist/ansible-proxmox-ai/issues/153)) ([a7ea6c2](https://github.com/dryvist/ansible-proxmox-ai/commit/a7ea6c27150b63a940e1db19dda36873879cd2eb))


### Bug Fixes

* **hermes:** normalize deployed metric patch ([#149](https://github.com/dryvist/ansible-proxmox-ai/issues/149)) ([87d9119](https://github.com/dryvist/ansible-proxmox-ai/commit/87d9119778ecd3169f9f01f6b4daca61db641aae))
* **hermes:** preserve token metric indentation ([#146](https://github.com/dryvist/ansible-proxmox-ai/issues/146)) ([16761a7](https://github.com/dryvist/ansible-proxmox-ai/commit/16761a75cdcbf42010dce2f92d6a12f9803c3061))
* **hermes:** recover wedged scheduler queue ([#139](https://github.com/dryvist/ansible-proxmox-ai/issues/139)) ([58a2c2d](https://github.com/dryvist/ansible-proxmox-ai/commit/58a2c2d61c1d554003c8eaf68fe30b680b7a8070))
* **hermes:** retain prompt catalog build ([#150](https://github.com/dryvist/ansible-proxmox-ai/issues/150)) ([eb8f1c1](https://github.com/dryvist/ansible-proxmox-ai/commit/eb8f1c1728224108a679eca5f4650e43602fa5fd))
* **hermes:** route inference through 9b alias ([c371b73](https://github.com/dryvist/ansible-proxmox-ai/commit/c371b7319a6f273bfb828341b79c5707a3112fa4))
* **hermes:** run Kanban workers through goal loop ([#141](https://github.com/dryvist/ansible-proxmox-ai/issues/141)) ([b973b62](https://github.com/dryvist/ansible-proxmox-ai/commit/b973b62a248a569f0dab6f0ff82502137b834a8f))
* **hermes:** use proven model for goal judging ([#142](https://github.com/dryvist/ansible-proxmox-ai/issues/142)) ([db78dd0](https://github.com/dryvist/ansible-proxmox-ai/commit/db78dd0e7c711a11521a5801e7cb2ba3dbc8ac56))
* **hermes:** use runtime goal judge and retry model calls once ([#144](https://github.com/dryvist/ansible-proxmox-ai/issues/144)) ([7997c9f](https://github.com/dryvist/ansible-proxmox-ai/commit/7997c9fe02f2e4138292049a2d16027de0dd75b1))
* **hermes:** use runtime-selected fast goal judge ([#143](https://github.com/dryvist/ansible-proxmox-ai/issues/143)) ([aac89f3](https://github.com/dryvist/ansible-proxmox-ai/commit/aac89f3e17e34b6b51ba31ca09a913b9c7ba01cc))

## [0.13.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.13.0...v0.13.1) (2026-07-22)


### Bug Fixes

* **openbao:** seed Hermes API key atomically ([bc1aa69](https://github.com/dryvist/ansible-proxmox-ai/commit/bc1aa6921aa2a601fec47dba408fa3e21030414c))
* **openbao:** seed Hermes API key atomically ([f78f11b](https://github.com/dryvist/ansible-proxmox-ai/commit/f78f11bdc1427176590f0d852dcdbe98da03da1b))

## [0.13.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.12.0...v0.13.0) (2026-07-22)


### Features

* **hermes_agent:** enforce kanban finalization via goal-mode loop ([9dd15c5](https://github.com/dryvist/ansible-proxmox-ai/commit/9dd15c55705c02cf477e62d58d0eb1f879351039))


### Bug Fixes

* **hermes_agent:** clamp compression traversal bounds ([f9f6015](https://github.com/dryvist/ansible-proxmox-ai/commit/f9f6015d48af3edde83cb28c4d01d943dbbdd7a2))
* **hermes_agent:** reconcile recurring goal mode ([#132](https://github.com/dryvist/ansible-proxmox-ai/issues/132)) ([6315f1a](https://github.com/dryvist/ansible-proxmox-ai/commit/6315f1a9abac8a1dde223b5d35f0e3b091b83765))

## [0.12.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.11.0...v0.12.0) (2026-07-21)


### Features

* **hermes_agent:** wire bot-pr-triage and docs-sync Kanban jobs ([a445839](https://github.com/dryvist/ansible-proxmox-ai/commit/a4458392357887feaea37bfd854ccb040c95e1e6))
* **hermes:** add authenticated dashboard service ([#127](https://github.com/dryvist/ansible-proxmox-ai/issues/127)) ([0e65eb2](https://github.com/dryvist/ansible-proxmox-ai/commit/0e65eb2654dcc0121580091957c5fe111f519af3))

## [0.11.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.10.0...v0.11.0) (2026-07-21)


### Features

* **hermes_agent:** add work-supply kanban cards (anomaly-hunt, docs-study, ai-news, daily-innovation, app-seeding) ([#115](https://github.com/dryvist/ansible-proxmox-ai/issues/115)) ([6dacbc6](https://github.com/dryvist/ansible-proxmox-ai/commit/6dacbc63739094734fdb46863e898ddbd4a94c82))
* **hermes_agent:** dial Splunk MCP through the shared agentgateway route ([#118](https://github.com/dryvist/ansible-proxmox-ai/issues/118)) ([ecd1dc7](https://github.com/dryvist/ansible-proxmox-ai/commit/ecd1dc751e5f24f90b52bed66f34736ad5b5ef21))
* **hermes_agent:** harden kanban card prompts for weak-model robustness ([#119](https://github.com/dryvist/ansible-proxmox-ai/issues/119)) ([535cff5](https://github.com/dryvist/ansible-proxmox-ai/commit/535cff5979cc1c7dae98cdfe56607473dac28c71))


### Bug Fixes

* **hermes_agent:** lazy-eval enqueuer name/selector defaults for 2.21 ([#116](https://github.com/dryvist/ansible-proxmox-ai/issues/116)) ([8f73132](https://github.com/dryvist/ansible-proxmox-ai/commit/8f731320976650e02c6703e7d064352686def135))
* **hermes_agent:** set kanban.default_assignee so ready cards dispatch ([#117](https://github.com/dryvist/ansible-proxmox-ai/issues/117)) ([b8c462c](https://github.com/dryvist/ansible-proxmox-ai/commit/b8c462cdc82399dbb08560ea0ea4463bbad97d86))

## [0.10.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.9.0...v0.10.0) (2026-07-21)


### Features

* **hermes_agent:** ping external deadman on healthy brain probe ([#102](https://github.com/dryvist/ansible-proxmox-ai/issues/102)) ([3a5aaa4](https://github.com/dryvist/ansible-proxmox-ai/commit/3a5aaa42c16b3ed7905bade9f946a44b9adb8e11))


### Bug Fixes

* **hermes_agent:** remove superseded agentic crons on kanban converge ([#105](https://github.com/dryvist/ansible-proxmox-ai/issues/105)) ([66e241e](https://github.com/dryvist/ansible-proxmox-ai/commit/66e241e480382605aabe5130b2eb653f76cbe9c6))
* **hermes:** point brain-watchdog ntfy page at the correct DNS zone ([#101](https://github.com/dryvist/ansible-proxmox-ai/issues/101)) ([f65f7d2](https://github.com/dryvist/ansible-proxmox-ai/commit/f65f7d29eb035bafa61a8a4307862fdc1e8608f5))

## [0.9.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.8.0...v0.9.0) (2026-07-21)


### Features

* **hermes_agent:** decouple hermes brain from ai-default (behavior-neutral pin) ([#59](https://github.com/dryvist/ansible-proxmox-ai/issues/59)) ([d77bc52](https://github.com/dryvist/ansible-proxmox-ai/commit/d77bc525bf6a3505589cb4cf8184378d2bcfd698))
* **hermes:** migrate cron fleet to Kanban cards with script-only enqueuers ([#97](https://github.com/dryvist/ansible-proxmox-ai/issues/97)) ([4f5e848](https://github.com/dryvist/ansible-proxmox-ai/commit/4f5e84842a8c3deeae4e2efd2b8ea3d83dee2d9d)), closes [#83](https://github.com/dryvist/ansible-proxmox-ai/issues/83)
* **llm_router:** optional same-model standby brain backend (default off) ([#58](https://github.com/dryvist/ansible-proxmox-ai/issues/58)) ([0de42ac](https://github.com/dryvist/ansible-proxmox-ai/commit/0de42acf575930514cd99d2fe63d814c4ed3598e))

## [0.8.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.7.1...v0.8.0) (2026-07-20)


### Features

* **hermes_agent:** set agent log level to DEBUG for pre-error context ([#92](https://github.com/dryvist/ansible-proxmox-ai/issues/92)) ([0b36733](https://github.com/dryvist/ansible-proxmox-ai/commit/0b367335e7fd4fd89263d7762e0e5664d9a37a39))


### Bug Fixes

* **hermes_agent:** halve reserved output tokens to widen usable context ([#91](https://github.com/dryvist/ansible-proxmox-ai/issues/91)) ([644a825](https://github.com/dryvist/ansible-proxmox-ai/commit/644a825117b96b02f3bf163628349defd883ff58))
* **hermes:** restart the gateway on resume, before the cron fleet wakes ([#93](https://github.com/dryvist/ansible-proxmox-ai/issues/93)) ([bb81405](https://github.com/dryvist/ansible-proxmox-ai/commit/bb81405aa073bd0c03c37b29612fe823e1598274))

## [0.7.1](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.7.0...v0.7.1) (2026-07-20)


### Bug Fixes

* **hermes_agent:** own gateway Restart=always in the unit; drop stale policy drop-in ([#87](https://github.com/dryvist/ansible-proxmox-ai/issues/87)) ([1f1d5ff](https://github.com/dryvist/ansible-proxmox-ai/commit/1f1d5ff0207a7b2f7a49c7c10a3f4e84455435d3))
* **hermes_agent:** pin session_reset policy + always-restart gateway ([#85](https://github.com/dryvist/ansible-proxmox-ai/issues/85)) ([99b8b67](https://github.com/dryvist/ansible-proxmox-ai/commit/99b8b6775d1a63339fed8e2144d9eafac81c4fed))
* **qdrant:** stop pinning molecule verify to a full image tag ([#84](https://github.com/dryvist/ansible-proxmox-ai/issues/84)) ([29c694f](https://github.com/dryvist/ansible-proxmox-ai/commit/29c694fb696682c74b164e7abcc184e1529ee338))

## [0.7.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.6.0...v0.7.0) (2026-07-20)


### Features

* **hermes_agent:** forward hermes unit logs to dedicated hermes index ([#74](https://github.com/dryvist/ansible-proxmox-ai/issues/74)) ([132aa89](https://github.com/dryvist/ansible-proxmox-ai/commit/132aa89f291d730372c4a99c8067532be2a6b32b))

## [0.6.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.5.0...v0.6.0) (2026-07-20)


### Features

* **ai:** make the fabric brain an OpenBao runtime var, not a converge value ([#49](https://github.com/dryvist/ansible-proxmox-ai/issues/49)) ([ec4ad81](https://github.com/dryvist/ansible-proxmox-ai/commit/ec4ad81a429df565da3bdf040843613b3db45dbf))
* consume central application prompts (pinned ai-llm-prompts catalog) ([#56](https://github.com/dryvist/ansible-proxmox-ai/issues/56)) ([b4be970](https://github.com/dryvist/ansible-proxmox-ai/commit/b4be970a112c52311b2fd067a6a5ba599fd3a58c))
* **hermes_agent:** alert when the brain-health watchdog itself crashes ([f0ecfe8](https://github.com/dryvist/ansible-proxmox-ai/commit/f0ecfe802e35e997b598a0250ddbf39a26ff7412))
* **hermes_agent:** brain-watchdog sustained-flap escalation (INC-17083) ([#60](https://github.com/dryvist/ansible-proxmox-ai/issues/60)) ([814e2a8](https://github.com/dryvist/ansible-proxmox-ai/commit/814e2a8ec5ec6702b298886513008c2d85603930))
* **hermes_agent:** delta-discipline cron prompts and watchdog flap coalescing ([5125af5](https://github.com/dryvist/ansible-proxmox-ai/commit/5125af596d44bf785d73a9af584fdeeb0f854bda))
* **hermes:** 3-tier Slack routing + daily summary + proactive Zammad review ([#51](https://github.com/dryvist/ansible-proxmox-ai/issues/51)) ([9c20309](https://github.com/dryvist/ansible-proxmox-ai/commit/9c2030951a195c8fdf4b03bd2ea6bb7c8df99c5b))
* **hermes:** bound the kanban dispatcher and open cron card-creation ([#52](https://github.com/dryvist/ansible-proxmox-ai/issues/52)) ([f380aec](https://github.com/dryvist/ansible-proxmox-ai/commit/f380aec57a1beadfc6232784316a7b0b1f7d3571))
* **llm_router:** openrouter/* dynamic tier — any current model, budget-gated ([#55](https://github.com/dryvist/ansible-proxmox-ai/issues/55)) ([4dd46ee](https://github.com/dryvist/ansible-proxmox-ai/commit/4dd46ee675f0ad0f3eb507a681506923dc3d32c5))
* **llm_router:** register the two-Mac cluster brain behind the gate's :11440 site ([4304255](https://github.com/dryvist/ansible-proxmox-ai/commit/43042558476da83f5204ff7b081439a05725854e))
* Qwen3-Next-80B-A3B-Instruct becomes the fleet brain + compression model ([7d63a60](https://github.com/dryvist/ansible-proxmox-ai/commit/7d63a609a63a99086a4e0f4ebcc8e943c98f4bfb))


### Bug Fixes

* **ai:** point fabric default + Hermes compression at deepseek-v4-flash (stability stopgap); hourly Slack heartbeat ([#44](https://github.com/dryvist/ansible-proxmox-ai/issues/44)) ([74e54a4](https://github.com/dryvist/ansible-proxmox-ai/commit/74e54a4db1fbe97912978306390f78cb47a21c4d))
* **hermes_agent:** correct role's repo-of-record after ansible-proxmox-apps split ([92ea41b](https://github.com/dryvist/ansible-proxmox-ai/commit/92ea41b7ca8d1062d6d1353e310185b71e1bda6c))
* **hermes:** seed cron jobs via argv — prompt punctuation broke cmd splitting ([#53](https://github.com/dryvist/ansible-proxmox-ai/issues/53)) ([8b020fb](https://github.com/dryvist/ansible-proxmox-ai/commit/8b020fbf35139a0bbf1405b0d1a19c57a97cf375))
* **hindsight_docker:** size the readiness gate for a cold start ([303b55d](https://github.com/dryvist/ansible-proxmox-ai/commit/303b55d84b5e114f861194c145f7dac0b79bf9b5))
* **hindsight:** run MCP stateless so the HA pool needs no session affinity ([#42](https://github.com/dryvist/ansible-proxmox-ai/issues/42)) ([d07d480](https://github.com/dryvist/ansible-proxmox-ai/commit/d07d4802ed78b7dc2c0386e6c962af33d65190fb))
* **hindsight:** wire up the memory service that never ran ([be6a92a](https://github.com/dryvist/ansible-proxmox-ai/commit/be6a92a690e45ce3a656ae97dfdccf223cde2796))

## [0.5.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.4.0...v0.5.0) (2026-07-17)


### Features

* **agentgateway:** drop transitional /&lt;name&gt;/mcp route aliases ([325ec2c](https://github.com/dryvist/ansible-proxmox-ai/commit/325ec2c3f399fc91927372f83ce49da80a9cbfea))
* **agentgateway:** read-only docs-search MCP route over the RAG collection ([c308a4b](https://github.com/dryvist/ansible-proxmox-ai/commit/c308a4b8af5fa3a9f2406e8c7e69206dfef21792)), closes [#22](https://github.com/dryvist/ansible-proxmox-ai/issues/22)


### Bug Fixes

* **agentgateway:** embed docs-search queries via the router, not in-container ([85c2f96](https://github.com/dryvist/ansible-proxmox-ai/commit/85c2f96ccb76cfc7b7ab87bd74187a9bd91ab02a)), closes [#22](https://github.com/dryvist/ansible-proxmox-ai/issues/22)
* **agentgateway:** pin the docs-search server path to /mcp/ ([72a587f](https://github.com/dryvist/ansible-proxmox-ai/commit/72a587f91dd7afc548bfde29b4c97ff7b9e59d20))
* **agentgateway:** search the docs collection's unnamed dense vector ([fd68cee](https://github.com/dryvist/ansible-proxmox-ai/commit/fd68ceec0e778c55df9c4dcc2d5b6a63302960bb))
* **hindsight:** publish bao_apps_secrets so the memory role resolves its credentials ([#30](https://github.com/dryvist/ansible-proxmox-ai/issues/30)) ([3ba4851](https://github.com/dryvist/ansible-proxmox-ai/commit/3ba4851e815a126c150bb77b9204a3b483bcc15e))
* **llamaindex:** raise the indexer's Qdrant client timeout ([bb32c61](https://github.com/dryvist/ansible-proxmox-ai/commit/bb32c614900e1d3adf7be2d154b717f501a82ef3))

## [0.4.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.3.0...v0.4.0) (2026-07-17)


### ⚠ BREAKING CHANGES

* **agentgateway:** capability-named routes without the /mcp suffix

### Features

* **agentgateway,hermes:** point memory at the standalone HA Hindsight service ([#14](https://github.com/dryvist/ansible-proxmox-ai/issues/14)) ([52ec896](https://github.com/dryvist/ansible-proxmox-ai/commit/52ec896a6bbf84db8ae0aefe8a8714bd6a79d183))
* **agentgateway:** capability-named routes without the /mcp suffix ([1fdab1f](https://github.com/dryvist/ansible-proxmox-ai/commit/1fdab1f58f238225ad6e9300dcfc98d69d7f3e78))
* **hindsight_docker:** Hindsight agent-memory service role + molecule scenario ([#13](https://github.com/dryvist/ansible-proxmox-ai/issues/13)) ([2dc5a68](https://github.com/dryvist/ansible-proxmox-ai/commit/2dc5a685b5524e41e8ace22009371847e28c40b6))
* **openbao_secrets:** fetch the apps/hindsight credentials for hindsight_docker ([#23](https://github.com/dryvist/ansible-proxmox-ai/issues/23)) ([2853dba](https://github.com/dryvist/ansible-proxmox-ai/commit/2853dbacc9da410d88d6d5047d7df07cdb425ba0))

## [0.3.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.2.0...v0.3.0) (2026-07-17)


### Features

* self-sufficient deploy orchestration (site.yml + dynamic inventory) ([#17](https://github.com/dryvist/ansible-proxmox-ai/issues/17)) ([dd923a7](https://github.com/dryvist/ansible-proxmox-ai/commit/dd923a7a6d4699dd87a316007a9cf463a12e72b7))


### Bug Fixes

* **rag:** size embeddings physical batch to ctx; tune indexer chunks ([ea2bece](https://github.com/dryvist/ansible-proxmox-ai/commit/ea2bece844f159e45b85640bbff3b50fd2dd926c))

## [0.2.0](https://github.com/dryvist/ansible-proxmox-ai/compare/v0.1.0...v0.2.0) (2026-07-17)


### ⚠ BREAKING CHANGES

* **llm_router:** literal model_group_aliases for all consumer aliases; ban duplicates ([#3](https://github.com/dryvist/ansible-proxmox-ai/issues/3))

### Features

* **agentgateway,hermes:** front Qdrant with an MCP route agents can dial ([#7](https://github.com/dryvist/ansible-proxmox-ai/issues/7)) ([b41ecfa](https://github.com/dryvist/ansible-proxmox-ai/commit/b41ecfa18f3ff281e0bce418515ea801f9b226db))


### Bug Fixes

* **ci:** import docker_engine role required by *_docker role deps ([#5](https://github.com/dryvist/ansible-proxmox-ai/issues/5)) ([fa3c1bd](https://github.com/dryvist/ansible-proxmox-ai/commit/fa3c1bd4f9a9d95211f0ccb49b8fdeac38dc9ada))
* **ci:** prove and repair pull_request CI wiring on first PR ([ba44e93](https://github.com/dryvist/ansible-proxmox-ai/commit/ba44e93de39b8615e7209cb384cc5359a2acc7b8))
* **hermes_agent:** gateway cwd must be HERMES_HOME for the memory plugin ([#8](https://github.com/dryvist/ansible-proxmox-ai/issues/8)) ([5ea133c](https://github.com/dryvist/ansible-proxmox-ai/commit/5ea133cf9d1191eba8b9ff128908a1514675c10a))
* **hermes_agent:** pin hindsight-client to the plugin's required version ([#4](https://github.com/dryvist/ansible-proxmox-ai/issues/4)) ([5a695ef](https://github.com/dryvist/ansible-proxmox-ai/commit/5a695efc2cc16648f190abca043a0bde0e6cb8ee))
* **llm_router:** compress-death assert accepts literal model_group_aliases ([#9](https://github.com/dryvist/ansible-proxmox-ai/issues/9)) ([a9ca335](https://github.com/dryvist/ansible-proxmox-ai/commit/a9ca3353a89edda5402baf582d9413b6b99c3a30))


### Refactoring

* **llm_router:** literal model_group_aliases for all consumer aliases; ban duplicates ([#3](https://github.com/dryvist/ansible-proxmox-ai/issues/3)) ([df217c2](https://github.com/dryvist/ansible-proxmox-ai/commit/df217c241988f61b4b7c4892ac80f587b6be8715))
