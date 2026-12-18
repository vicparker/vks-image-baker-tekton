# VKS node images from Git with Tekton

Companion files for the Medium article "Building VKS node images with Tekton and the Image Baker".
A push to `main` of an image config repo bakes a VKS node image with `vcf kr bake` on a build host
and imports the OVA into a vSphere content library. A daily CronJob commits configs for new VKr releases.

| File | What it is | Apply with |
| --- | --- | --- |
| `build-host.yaml` | Build host as a VM Service VM (Docker, BuildKit, govc, VCF CLI, 600 GiB volume at `/mnt/repository`) | Supervisor context, after replacing the `PASSWORD_HASH`, `VM_IMAGE`, `VM_CLASS`, `STORAGE_CLASS` placeholders |
| `tasks.yaml` | Tasks `split`, `bake`, `import` | `kubectl -n <ns> apply -f` |
| `pipeline.yaml` | Pipeline `image-baker` (matrix bake, then import) | replace `build.example.com` and `my-library` first |
| `trigger.yaml` | EventListener, TriggerTemplate and RBAC for signed Gitea push webhooks | replace `NAMESPACE` first |
| `watcher.yaml` | Catalog watcher Task, ServiceAccount, daily CronJob | replace the Git URL and user first |
| `image-templates/*.yaml` | Plain Photon 5, Ubuntu 24.04 and RHEL 9 configs with `${KUBERNETES_VERSION}` and `${VMWARE_VERSION}` | copy into `templates/` of your image config repo |
| `image-templates/customized/*.yaml` | The same with Falco and kernel tuning | replace `BUILD_HOST` first |
| `customization/` | RPM specs and Makefile (`make -C customization/falco-site-config repo`, needs Docker), Ubuntu base image, kernel tuning files | see the article, Step 7 |

Secrets the pipeline expects in its namespace: `build-host` (username, password, known_hosts),
`vcenter` (url, username, password, insecure), `webhook` (token), `git-token` (token) and, for RHEL only, `redhat` (username, password).
Never commit passwords or tokens to this repo.

I run this pipeline for Photon 5, Ubuntu 24.04 and RHEL 9 images. The customized templates are adapted from the ones
I use, so read the log of your first bake: the Image Baker ignores fields it does not know. The `bake` Task downloads
configs with Gitea's `/raw/commit/<sha>/<path>` URL format; other Git servers need that line changed.
