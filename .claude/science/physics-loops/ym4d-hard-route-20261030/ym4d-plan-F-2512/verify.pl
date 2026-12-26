use strict;
use warnings;
use Digest::SHA qw(sha256_hex);
sub read_file {
  my ($path)=@_;
  open my $fh, '<', $path or die "$path $!";
  local $/;
  my $raw=<$fh>;
  close $fh or die "$path $!";
  return $raw;
}
my $out=read_file('../astra-F.md');
my @numbers=($out=~/\\tag\{(\d+)\}/g);
die 'equation numbering' unless join(',',@numbers) eq join(',',1..29);
for my $delims (['\\[','\\]'],['\\(','\\)'],['\\begin{','\\end{']) {
  my ($left,$right)=@$delims;
  my $nl=()=$out=~/\Q$left\E/g;
  my $nr=()=$out=~/\Q$right\E/g;
  die "$left $nl $right $nr" if $nl!=$nr;
}
my $text='';
my $number=0;
my @scripts=('Checks','Packing','Rotations','Radiation');
for my $i (1..5){
  my $l=read_file("lean$i.log");
  my $mem=read_file("memory$i.log");
  $mem =~ /System-wide memory free percentage: (\d+)%/ or die "no memory $i";
  die "insufficient $i" if $1<40;
  die "nonzero $i" unless read_file("status$i.log") eq "0\n";
  $text.=$l;
  if ($i==1) { die 'version' unless $l =~ /version 4\.36\.0,/; next; }
  my $base=$scripts[$i-2];
  my $s=read_file("$base.lean");
  die "replay restrictions" if $s =~ /\b(?:axiom|sorry|native_decide|admit)\b/;
  my @theorems=($s=~/^theorem (\w+)/mg);
  my @prints=($s=~/^#print axioms (\w+)/mg);
  my @actual=($l=~/^'[^.]+\.(\w+)'/mg);
  die "$base mismatch" unless join(',',@prints) eq join(',',@theorems) and join(',',@actual) eq join(',',@prints);
  die "$base unexpected diagnostics" if $l =~ /sorryAx|error:|warning:/;
  $number+=scalar @actual;
  print "$base.lean ",scalar @actual," ",sha256_hex($s),"\n";
}
die 'verbatim output' unless index($out,"\n```text\n$text```\n")>=0;
die 'count' unless $number==32;
die 'result line' unless $out =~ /\nRESULT: .+\n?\z/;
print "$number printed theorem reports. Verbatim match. 29 equation tags. Final result line present.\n";
print "astra-F.md ",sha256_hex($out),"\n";
