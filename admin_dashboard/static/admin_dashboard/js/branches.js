/**
 * Fetches branches from the server and updates the branches table.
 * Displays a loading spinner while fetching data.
 * If no branches are found, displays a "No Branches Found" message.
 * It also filters branches based on the search query.
 *
 * @param {string} [search=""] - The search query to filter branches.
 */
function fetchBranches(search = "") {
  var table = $("#branchesTableBody");
  table.empty();
  table.append(
    `<tr>
        <td colspan="6" class="text-center py-3">
            <div class="spinner-border text-primary " role="status">
                <span class="sr-only">Loading...</span>
            </div>
        </td>
    </tr>
    `
  );

  $.ajax({
    url: "/admin-app/api/branches/",
    type: "GET",
    data: {
      search: search,
    },
    success: function (response) {
      var data = response.branches;
      table.empty();
      if (data.length == 0) {
        table.append(
          `<tr><td colspan="6" class="text-center">No Branches Found</td></tr>`
        );
      } else {
        $.each(data, function (index, branch) {
          table.append(
            `<tr>
              <td>${index + 1}</td>
              <td>${branch.name}</td>
              <td>${branch.location}</td>
              <td>${branch.email}</td>
              <td>${branch.phone}</td>
              <td>${branch.created_at}</td>
              <td>
                <a href="/admin-app/branches/${
                  branch.slug
                }" class="btn btn-sm btn-info">Manage</a>
                <button class="btn btn-sm btn-primary"  onclick="openBranchModal({ 
                    id: '${branch.id}', 
                    name: '${branch.name}', 
                    location: '${branch.location}', 
                    phone: '${branch.phone}',
                    email: '${branch.email}'
                  })">Edit</button>
                <button class="btn btn-sm btn-danger"  onclick="configureDeleteModal('Branch', '${
                  branch.id
                }', '/admin-app/api/branch/delete/')">
                Delete
                </button>
              </td>
            </tr>`
          );
        });
      }
    },
  });
}

/**
 * Opens the branch modal for adding or editing a branch.
 *
 * @param {Object|null} branch - The branch data to populate the form with. If null, the form will be cleared for adding a new branch.
 * @param {number} branch.id - The ID of the branch.
 * @param {string} branch.name - The name of the branch.
 * @param {string} branch.location - The location of the branch.
 * @param {string} branch.phone - The phone number of the branch.
 * @param {string} branch.email - The email address of the branch.
 */
function openBranchModal(branch = null) {
  // Reset form validation and input values
  const form = $("#branchForm");
  form.removeClass("was-validated");
  form.find("input").removeClass("is-invalid");
  form.find(".invalid-feedback").text("");

  // Set modal title and button text based on action
  if (branch) {
    // Edit mode
    $("#branchModalLabel").text("Edit Branch");
    $("#branchModalSubmit").text("Update");

    // Populate form fields with branch data
    $("#branch-id").val(branch.id);
    $("#branch-name").val(branch.name);
    $("#branch-location").val(branch.location);
    $("#branch-phone").val(branch.phone);
    $("#branch-email").val(branch.email);
  } else {
    // Add mode
    $("#branchModalLabel").text("Add Branch");
    $("#branchModalSubmit").text("Save");

    // Clear form fields
    $("#branch-id").val("");
    $("#branch-name").val("");
    $("#branch-location").val("");
    $("#branch-phone").val("");
    $("#branch-email").val("");
  }

  // Show the modal
  $("#branchModal").modal("show");
}

/**
 * Initializes the branch form submission handler.
 *
 * This function sets up an event listener on the branch form to handle its submission via AJAX.
 * It performs client-side validation, sends the form data to the server, and handles the server's response.
 *
 * @function
 * @name createUpdateBranch
 *
 * @example
 * // Call this function to initialize the form submission handler
 * createUpdateBranch();
 *
 * @description
 * The function performs the following steps:
 * 1. Prevents the default form submission.
 * 2. Checks the form's validity using Bootstrap validation.
 * 3. Serializes the form data and sends it to the server via an AJAX POST request.
 * 4. Updates the submit button's state to indicate saving/updating.
 * 5. Handles the server's response:
 *    - If successful, shows a notification, refreshes the branch list, hides the modal, and resets the form.
 *    - If there are validation errors, displays them next to the corresponding form fields.
 *    - If an unexpected error occurs, shows an error notification.
 */
function createUpdateBranch() {
  const form = $("#branchForm");
  const btn = $("#branchModalSubmit");

  form.on("submit", function (e) {
    e.preventDefault();

    // Bootstrap validation check
    if (!this.checkValidity()) {
      form.addClass("was-validated");
      return;
    }

    // Remove validation classes if form is valid
    form.removeClass("was-validated");

    const formData = form.serialize();
    const url = form.attr("action");
    const id = $("#branch-id").val();

    // Set button to loading state
    const saving = `<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Saving...`;
    const updating = `<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Updating...`;
    btn.prop("disabled", true).html(id === "" ? saving : updating);

    // AJAX request
    $.ajax({
      url: url,
      type: "POST",
      data: formData,

      success: function (response) {
        btn.prop("disabled", false).text(id === "" ? "Save" : "Update");

        if (response.success) {
          showNotification(response.message, response.success);
          fetchBranches(); // Refresh the branch list
          $("#branchModal").modal("hide");

          // Reset form
          form[0].reset();
        } else {
          // Handle server-side validation errors
          const errors = response.errors;
          for (const field in errors) {
            const input = $(`[name="${field}"]`);
            input.addClass("is-invalid");
            input.siblings(".invalid-feedback").text(errors[field]);
          }
        }
      },

      error: function (error) {
        btn.prop("disabled", false).text(id === "" ? "Save" : "Update");

        const msg = error.responseJSON.message || "An error occurred";
        showNotification(msg, false);
      },
    });
  });
}

// document ready
$(document).ready(function () {
  fetchBranches();

  //   perform search
  $("#searchBranch").on("keyup", function () {
    var search = $(this).val();
    fetchBranches(search);
  });

  createUpdateBranch();

  //   handle delete
  $("#deleteRecordBtn").on("click", function (e) {
    e.preventDefault;
    deleteRecord(fetchBranches);
  });
});
