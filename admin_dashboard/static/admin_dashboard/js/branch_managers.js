/**
 * Fetches and displays managers associated with the current branch.
 *
 * Purpose:
 *    - Sends an AJAX GET request to retrieve branch-specific managers.
 *    - Dynamically populates the `#managersTableBody` table.
 *    - Provides appropriate UI feedback for loading, no results, or errors.
 *
 * Args:
 *    - search (string): Optional search query to filter managers (default: "").
 *
 * Updates:
 *    - Populates the table with branch manager data or displays appropriate messages.
 */
function loadBranchManagers(search = "") {
  const table = $("#managersTableBody");

  table.empty().html(`
            <tr>
                <td colspan="5" class="text-center">
                    <div class="spinner-border text-primary" role="status">
                        <span class="sr-only">Loading...</span>
                    </div>
                </td>
            </tr>
        `);

  const url = $("#branchContainer").data("branch-managers-url");

  $.ajax({
    url: url,
    type: "GET",
    data: {
      search: search,
    },
    success: function (response) {
      table.empty();
      if (response.managers.length > 0) {
        response.managers.forEach((manager, index) => {
          table.append(`
                        <tr>
                            <td>${index + 1}</td>
                            <td>
                               <a 
                                  href="/admin-app/managers/${
                                    manager.id
                                  }/profile/" 
                                  class="text-primary"
                                  title="View Profile"
                              >
                                  ${manager.name}
                              </a>
                            </td>
                            <td>${manager.email}</td>
                            <td>${manager.phone}</td>
                            <td>
                                <a 
                                    href="/admin-app/managers/${
                                      manager.id
                                    }/profile/" 
                                    class="btn btn-sm btn-primary"
                                >
                                    Profile
                                </a>
    
                                <button 
                                    class="btn btn-sm btn-danger"  
                                    onclick="configureDeleteModal('Manager', '${
                                      manager.id
                                    }', '/admin-app/api/manager/delete/')">
                                    Delete
                                </button>
                            </td>
                        </tr>
                    `);
        });
      } else {
        table.html(`
                        <tr>
                            <td colspan="5" class="text-center">
                                <div class="text-muted p-3">
                                    No manager found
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
                <td colspan="5" class="text-center">
                    <div class="text-danger">
                        ${error.statusText}
                    </div>
                </td>
            </tr>
              `);
    },
  });
}

/**
 * Handles form submission for creating a new branch manager.
 *
 * Purpose:
 *    - Validates the form using Bootstrap's validation classes.
 *    - Submits form data via an AJAX POST request to create a new manager.
 *    - Provides UI feedback, such as loading indicators, success messages, or validation errors.
 *
 * Updates:
 *    - On success: Closes the modal, resets the form, reloads the manager list, and shows a notification.
 *    - On failure: Displays server-side validation errors.
 */
function createBranchManager() {
  const form = $("#addManagerForm"); // Assuming this is the form ID for the manager
  let btn = form.find("button[type='submit']");

  form.on("submit", function (e) {
    e.preventDefault();
    btn.prop("disabled", true).html(`
            <span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span>
            Loading...
            `);

    // Trigger Bootstrap validation
    if (!this.checkValidity()) {
      e.stopPropagation();
      form.addClass("was-validated");
      btn.prop("disabled", false).html("Save");
      return;
    }

    const url = form.attr("action");
    const data = form.serialize();

    // Reset validation messages
    form.find(".invalid-feedback").text("");

    $.ajax({
      url: url,
      type: "POST",
      data: data,
      success: function (response) {
        btn.prop("disabled", false).html("Save");

        if (response.success) {
          // Hide modal and reset form
          $("#createBranchManagerModal").modal("hide");
          form.trigger("reset");
          form.removeClass("was-validated");

          // Reload manager list
          loadBranchManagers(); // Assuming you have a function to load managers

          // Show notification
          showNotification(response.message, response.success);
        } else {
          // Handle server-side validation errors
          if (response.errors) {
            for (const [key, value] of Object.entries(response.errors)) {
              const inputField = $(`[name="${key}"]`);
              inputField.addClass("is-invalid");
              inputField.next(".invalid-feedback").text(value);
            }
          }
        }
      },
      error: function (error) {
        btn.prop("disabled", false).html("Save");
        console.error(error);
        showNotification(error.statusText, false);
      },
    });
  });
}

// document ready
$(function () {
  // load branch managers
  loadBranchManagers();

  // search branch managers
  $("#searchBranchManagers").on("keyup", function () {
    loadBranchManagers($(this).val());
  });

  // create branch manager
  createBranchManager();

  // Handle delete action
  $("#deleteRecordBtn").on("click", function (e) {
    e.preventDefault;
    deleteRecord(loadBranchManagers); // Reload data after deletion
  });
});
