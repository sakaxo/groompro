function loadStylistsForDisplay(search = "") {
  const table = $("#stylistTableBody");
  table.empty().html(`
        <tr>
            <td colspan="7" class="text-center">
                <div class="spinner-border text-primary" role="status">
                    <span class="sr-only">Loading...</span>
                </div>
            </td>
        </tr>
    `);

  $.ajax({
    url: "/admin-app/api/stylists/",
    type: "GET",
    data: {
      search: search,
    },
    success: function (response) {
      table.empty();
      console.log(response);
      if (response.stylists.length > 0) {
        response.stylists.forEach((stylist, index) => {
          let statusBadge;
          switch (stylist.status) {
            case "active":
              statusBadge = `<span class="badge text-bg-success">Active</span>`;
              break;
            case "on_leave":
              statusBadge = `<span class="badge text-bg-warning">On Leave</span>`;
              break;
            case "retired":
              statusBadge = `<span class="badge text-bg-danger">Retired</span>`;
              break;
            default:
              statusBadge = `<span class="badge text-bg-secondary">Unknown</span>`;
              break;
          }
          table.append(`
                    <tr>
                        <td>${index + 1}</td>
                        <td>${stylist.name}</td>
                        <td>${stylist.email}</td>
                        <td>${stylist.phone}</td>
                        <td>${stylist.branch}</td>
                        <td>${statusBadge}</td>
                        <td>
                            <a 
                                href="/admin-app/stylists/${
                                  stylist.id
                                }/profile/" 
                                class="btn btn-sm btn-primary"
                            >
                                Profile
                            </a>

                            <button 
                                class="btn btn-sm btn-danger"  
                                onclick="configureDeleteModal('Stylist', '${
                                  stylist.id
                                }', '/admin-app/api/stylist/delete/')">
                                Delete
                              </button>
                        </td>
                        `);
        });
      } else {
        table.html(`
                    <tr>
                        <td colspan="7" class="text-center">
                            <div class="text-muted p-3" >
                                No stylist found
                            </div>
                        </td>
                    </tr>
                `);
      }
    },
    error: function (error) {
      console.error(error);
      table.html(`
        <tr>
            <td colspan="7" class="text-center">
                <div class="text-danger" >
                    ${error.statusText}
                </div>
            </td>
        </tr>
          `);
    },
  });
}

// document ready function
$(document).ready(function () {
  loadStylistsForDisplay();
  $("#searchStylist").on("keyup", function () {
    loadStylistsForDisplay($(this).val());
  });

  //   handle delete
  $("#deleteRecordBtn").on("click", function (e) {
    e.preventDefault;
    deleteRecord(loadStylistsForDisplay);
  });
});
