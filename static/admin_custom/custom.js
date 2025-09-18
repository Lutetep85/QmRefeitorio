document.addEventListener("DOMContentLoaded", function () {
    document.querySelectorAll(".popup-img").forEach(img => {
        img.addEventListener("click", function (e) {
            e.preventDefault();
            let modal = document.createElement("div");
            modal.id = "imgModal";
            modal.innerHTML = `
                <div style="
                    position:fixed;top:0;left:0;width:100%;height:100%;
                    background:rgba(0,0,0,0.8);display:flex;
                    align-items:center;justify-content:center;z-index:9999;">
                    <img src="${this.dataset.full}" style="max-width:90%;max-height:90%;border-radius:10px;" />
                    <span style="
                        position:absolute;top:20px;right:40px;font-size:40px;
                        color:white;cursor:pointer;">&times;</span>
                </div>
            `;
            document.body.appendChild(modal);

            modal.querySelector("span").onclick = function () {
                modal.remove();
            };
        });
    });
});
