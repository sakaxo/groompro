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
                <a href="/admin-app/branchs/${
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
                }', '/admin-app/api/branch/delete/')">Delete</button>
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
 * @param {Object|null} branch - The branch data to populate the form fields with. If null, the form will be prepared for adding a new branch.
 * @param {number} branch.id - The ID of the branch.
 * @param {string} branch.name - The name of the branch.
 * @param {string} branch.location - The location of the branch.
 * @param {string} branch.phone - The phone number of the branch.
 */
function openBranchModal(branch = null) {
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
 * Handles the creation and updating of a branch.
 *
 * This function validates the form data, disables the submit button, and
 * sends an AJAX request to the server to either create or update a branch
 * based on the presence of an ID. It also handles the UI updates and
 * notifications based on the server response.
 *
 * @function
 * @name createUpdateBranch
 *
 * @example
 * // Call this function when the form is submitted
 * createUpdateBranch();
 */
function createUpdateBranch() {
  let btn = $("#branchModalSubmit");
  let saving = `<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Saving...`;
  let updating = `<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Updating...`;

  //   get form data for validation
  var id = $("#branch-id").val();
  var name = $("#branch-name").val();
  var location = $("#branch-location").val();
  var phone = $("#branch-phone").val();
  var email = $("#branch-email").val();

  btn.prop("disabled", true);
  btn.html(id === "" ? saving : updating);

  let isValid = true;
  $(".form-control").removeClass("border-danger");

  if (name === "") {
    $("#branch-name").addClass("border-danger");
    isValid = false;
  }

  if (location === "") {
    $("#branch-location").addClass("border-danger");
    isValid = false;
  }

  if (phone === "") {
    $("#branch-phone").addClass("border-danger");
    isValid = false;
  }

  if (email === "") {
    $("#branch-email").addClass("border-danger");
    isValid = false;
  }

  if (!isValid) {
    btn.prop("disabled", false);
    btn.text(id === "" ? "Save" : "Update");
    return;
  }

  const formData = $("#branchForm").serialize();
  const url = $("#branchForm").attr("action");

  $.ajax({
    url: url,
    type: "POST",

    data: formData,

    success: function (response) {
      btn.prop("disabled", false);
      btn.text(id === "" ? "Save" : "Update");

      if (response.success) {
        showNotification(response.message, true);
        fetchBranches();
        $("#branchModal").modal("hide");
      } else {
        showNotification(response.message, false);
      }
    },

    error: function (error) {
      btn.prop("disabled", false);
      btn.text(id === "" ? "Save" : "Update");

      const msg = error.responseJSON.message || "An unexpected error occurred";
      showNotification(msg, false);
    },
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

  //   handle form submission
  $("#branchForm").on("submit", function (e) {
    e.preventDefault();
    createUpdateBranch();
  });

  //   handle delete
  $("#deleteRecordBtn").on("click", function (e) {
    e.preventDefault;
    deleteRecord(fetchBranches);
  });
});
